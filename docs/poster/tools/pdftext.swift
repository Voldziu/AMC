// Prints the text layer of a PDF (all pages), as macOS PDFKit extracts it.
// Usage: swift docs/poster/tools/pdftext.swift <file.pdf>
import Foundation
import PDFKit

guard CommandLine.arguments.count == 2,
      let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])) else {
    fputs("usage: pdftext.swift <file.pdf>\n", stderr)
    exit(2)
}
for i in 0..<doc.pageCount {
    print(doc.page(at: i)?.string ?? "")
}
