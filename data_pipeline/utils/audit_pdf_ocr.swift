// Read-only OCR of official PDF evidence. macOS PDFKit + Vision; vi-VT is the
// Vietnamese identifier reported by supportedRecognitionLanguages on this host.
import Foundation
import PDFKit
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    fatalError("Usage: audit_pdf_ocr PDF OUTPUT [START_PAGE END_PAGE]")
}
let start = args.count > 3 ? Int(args[3])! - 1 : 0
let end = args.count > 4 ? min(Int(args[4])!, doc.pageCount) : doc.pageCount
var output = ""
for index in start..<end {
    autoreleasepool {
        guard let page = doc.page(at: index) else { return }
        let rect = page.bounds(for: .mediaBox)
        let scale: CGFloat = 2.3
        let width = Int(rect.width * scale), height = Int(rect.height * scale)
        guard let ctx = CGContext(data: nil, width: width, height: height,
            bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(),
            bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return }
        ctx.setFillColor(NSColor.white.cgColor)
        ctx.fill(CGRect(x: 0, y: 0, width: width, height: height))
        ctx.scaleBy(x: scale, y: scale)
        page.draw(with: .mediaBox, to: ctx)
        guard let img = ctx.makeImage() else { return }
        let request = VNRecognizeTextRequest()
        request.recognitionLevel = .accurate
        request.recognitionLanguages = ["vi-VT", "en-US"]
        request.usesLanguageCorrection = false
        do {
            try VNImageRequestHandler(cgImage: img).perform([request])
            let lines = (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
            output += "\n[[PDF_PAGE_\(index+1)]]\n" + lines.joined(separator: "\n") + "\n"
            print("page \(index+1)/\(doc.pageCount): \(lines.count) lines")
            fflush(stdout)
        } catch {
            output += "\n[[PDF_PAGE_\(index+1)_OCR_ERROR]]\n\(error)\n"
        }
    }
}
try output.write(toFile: args[2], atomically: true, encoding: .utf8)
