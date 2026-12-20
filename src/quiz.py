from extractor import extract_pdf
import random

def get_sentences(pages):
    sentences = []
    for page in pages:
        text = page['page_content']
        raw_sentences = text.split(". ")
        for sentence in raw_sentences:
            clean_sentence = sentence.strip()
            if len(clean_sentence) > 50 and len(clean_sentence)<200:
                sentences.append(clean_sentence)
    return sentences
def create_question(sentence):
    words = sentence.split()
    good_words = []
    for word in words:
        if len(word) > 5 and word.isalpha():
            good_words.append(word)
    if not good_words:
        return None    

    answer = random.choice(good_words)
    question = sentence.replace(answer,".......",1)
    que_ans = {
        "question": question,
        "answer": answer
    }
    return que_ans

##Generate a Full Multi-Question Quiz
def generate_quiz(pages,num_question = 5):
    all_sentences = get_sentences(pages)
    (random.shuffle(all_sentences))   
    quiz = []
    for sentence in all_sentences:
        q = create_question(sentence)
        if q is not None:
            quiz.append(q)
        if len(quiz) == num_question:
            break
    return quiz
if __name__ == "__main__":
    pages = extract_pdf("pdfs/ArtOfWar.pdf")
    # print(len(all_sentences))
    # for i in all_sentences[:3]:
    #     print(i)
    quiz= generate_quiz(pages, 5)
    for num, item in enumerate(quiz, start=1):
        print(f"Q{num}: {item['question']}")