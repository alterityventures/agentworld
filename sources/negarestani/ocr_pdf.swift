// ocr_pdf.swift — OCR a PDF via Vision (macOS). Renders each page via PDFKit
// then runs VNRecognizeTextRequest. Usage: swift ocr_pdf.swift input.pdf output.txt [startPage] [endPage]
import Foundation
import PDFKit
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count >= 3 else {
    print("usage: swift ocr_pdf.swift input.pdf output.txt [startPage] [endPage]")
    exit(1)
}
let inputURL = URL(fileURLWithPath: args[1])
let outputURL = URL(fileURLWithPath: args[2])
let startPage = args.count > 3 ? Int(args[3])! - 1 : 0
let endPage = args.count > 4 ? Int(args[4])! - 1 : Int.max

guard let doc = PDFDocument(url: inputURL) else {
    print("cannot open PDF")
    exit(1)
}
let pageCount = doc.pageCount
let last = min(endPage, pageCount - 1)
print("pages: \(pageCount), OCR range: \(startPage+1)...\(last+1)")

var results: [String] = []
let sem = DispatchSemaphore(value: 0)

for i in startPage...max(startPage, last) {
    guard let page = doc.page(at: i) else { continue }
    let bounds = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.5
    let width = max(1, bounds.width * scale)
    let height = max(1, bounds.height * scale)
    let img = NSImage(size: NSSize(width: width, height: height))
    img.lockFocus()
    let ctx = NSGraphicsContext.current
    ctx?.cgContext.interpolationQuality = .high
    // white background
    NSColor.white.setFill()
    ctx?.cgContext.fill(CGRect(x: 0, y: 0, width: width, height: height))
    page.draw(with: .mediaBox, to: ctx!.cgContext)
    img.unlockFocus()
    guard let cgimg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        print("page \(i+1): render failed")
        continue
    }
    let request = VNRecognizeTextRequest { req, _ in
        var lines: [String] = []
        for obs in (req.results ?? []) as [VNRecognizedTextObservation] {
            if let txt = obs.topCandidates(1).first?.string {
                lines.append(txt)
            }
        }
        results.append("=== PAGE \(i + 1) ===\n" + lines.joined(separator: "\n"))
        sem.signal()
    }
    request.recognitionLevel = VNRequestTextRecognitionLevel.accurate
    request.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cgimg, options: [:])
    do {
        try handler.perform([request])
    } catch {
        print("page \(i+1): OCR failed \(error)")
        results.append("=== PAGE \(i + 1) === (OCR FAILED)")
        sem.signal()
    }
    _ = sem.wait(timeout: .distantFuture)
    if (i + 1) % 20 == 0 {
        try? results.joined(separator: "\n\n").write(to: outputURL, atomically: true, encoding: .utf8)
        print("checkpoint at page \(i+1)")
    }
}

let full = results.joined(separator: "\n\n")
try! full.write(to: outputURL, atomically: true, encoding: .utf8)
print("done: \(full.count) chars -> \(outputURL.path)")