import pymupdf
def extract_pdf(file_path):


    all_pages = []

    ##print pages content with according to pages and storing them into the list
    with pymupdf.open(file_path) as doc:
        for page_num,page in enumerate(doc, start = 1):
            raw_text = page.get_text()#storing the pages into the string
            clean_text = " ".join(raw_text.split())##cleaning /n and other tabs and spaces from the text
            if clean_text:#check whether the string is empty or not
                pages_info = {
                    "page_num" : page_num,
                    "page_content" : clean_text
                }
                all_pages.append(pages_info)
    return all_pages

if __name__ == "__main__":
    
    pages = extract_pdf("pdfs/ArtOfWar.pdf")
    print(len(pages))

    print(pages[0])

