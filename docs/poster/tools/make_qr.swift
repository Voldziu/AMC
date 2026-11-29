// Generates a QR code as a crisp vector SVG (one <rect> per dark module) using macOS CoreImage.
// Usage: swift docs/poster/tools/make_qr.swift <url> <out.svg>
import CoreImage
import Foundation

let args = CommandLine.arguments
guard args.count == 3 else { fputs("usage: make_qr.swift <url> <out.svg>\n", stderr); exit(2) }
let filter = CIFilter(name: "CIQRCodeGenerator")!
filter.setValue(args[1].data(using: .utf8), forKey: "inputMessage")
filter.setValue("M", forKey: "inputCorrectionLevel")
let image = filter.outputImage!
let w = Int(image.extent.width), h = Int(image.extent.height)
let context = CIContext()
var pixels = [UInt8](repeating: 0, count: w * h * 4)
context.render(image, toBitmap: &pixels, rowBytes: w * 4, bounds: image.extent,
               format: .RGBA8, colorSpace: CGColorSpaceCreateDeviceRGB())
// CoreImage adds a 1-module quiet zone on each side; keep it, the poster adds white space anyway.
var rects = ""
for y in 0..<h {
    for x in 0..<w where pixels[(y * w + x) * 4] < 128 {
        rects += "<rect x=\"\(x)\" y=\"\(y)\" width=\"1.02\" height=\"1.02\"/>"
    }
}
let svg = """
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 \(w) \(h)" width="\(w)mm" height="\(h)mm" shape-rendering="crispEdges">
<rect width="\(w)" height="\(h)" fill="#ffffff"/><g fill="#000000">\(rects)</g></svg>
"""
try! svg.write(toFile: args[2], atomically: true, encoding: .utf8)
print("QR \(w)x\(h) modules -> \(args[2])")
