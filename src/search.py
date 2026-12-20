from extractor import extract_pdf
def search_pages(pages,keyword):
    match = []
    for page in pages:
        hits = page['page_content'].lower().count(keyword.lower())
        if hits > 0:
            text = page['page_content']
            pos = page['page_content'].lower().find(keyword.lower())##to find the exact character position where the word first appears
            start = max(0, pos - 60)
            end = min(len(text), pos + 60)
            snippet = text[start:end]
            result_info= {
                "page_num" : page.get("page_num"),
                "hits" : hits,
                "snippet": snippet
            }
            match.append(result_info)
    match.sort(key= get_hits ,reverse=True)
    return match
    

def get_hits(pages_info):
    return pages_info["hits"]

if __name__ == "__main__":
    pages  = extract_pdf("pdfs/ArtOfWar.pdf")
    results = search_pages(pages, "army")
    print(len(results))
    for item in results[:3]:
        print(item)
