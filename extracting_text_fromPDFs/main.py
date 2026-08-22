from pdfreader import SimplePDFViewer

def extract_text_from_PDF(pdf_file: str):
    with open(pdf_file, 'rb') as pdf:
        viewer = SimplePDFViewer(pdf)
        pdf_text = []
        for canvas in viewer:
            content = "".join(canvas.strings)
            pdf_text.append(content)

    return pdf_text


if __name__ == "__main__":
    extracted_text = extract_text_from_PDF("data/Dacia Duster.pdf")
    for text in extracted_text:
        print(f"{text} -------------------------------------------------------")