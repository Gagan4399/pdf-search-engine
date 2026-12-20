import os 
from extractor import extract_pdf
from search import search_pages
from quiz import generate_quiz
import tkinter as tk
from tkinter import filedialog
#function for user to choosing the pdf

def choose_pdf():
    # while True:
    #     path = input("Upload the pdf of your: ").strip().strip("'").strip('"')
    #     if not os.path.exists(path):
    #         print("File not found! Check the path and try again.")
    #     elif not path.lower().endswith(".pdf"):
    #         print("Its not a pdf file. Please enter a pdf file")
    #     else:
    #         return path
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    file_path = filedialog.askopenfilename(title="Select a PDF file",
    filetypes=[("PDF Files", "*.pdf")]
    )
    root.destroy()
    return file_path



def main():
    print("Please select a pdf file")
    pdf_path = choose_pdf()
    if not pdf_path:
    
        print("No file selected. Goodbye!")
        return
    pages = extract_pdf(pdf_path)
    print("Loaded PDF! Ready to go.")

    while True:
        print("1. Search Pdf")
        print("2. Take a Quiz")
        print("3. Quit")
        choice = input("Choose An Option from 1-3 :").strip()
        if choice == "1":
            keyword = input("Enter the word you want to search!: ").strip()
            results = search_pages(pages,keyword)
            if not results:
                print("No matches found!")
            else:
                print(f"\nFound {len(results)} matching pages. Top 5:")
                for i in results[:5]:
                    print(f"Page Number: {i['page_num']},\n WordCount: {i['hits']},\n Line: {i['snippet']}")
        #generating the quiz
        elif choice == "2":
            quiz = generate_quiz(pages,5)
            score = 0
            for num,item in enumerate(quiz,start = 1):
                print(f"\nQ{num}:{item['question']}")
                answer = input("Enter your answer: ").strip().lower()

                if answer == item["answer"].lower():
                    print("Correct Answer!")
                    score +=1
                else:
                    print("Wrong Answer")
                    print(f"Correct Answer: {item['answer']}")

            print(f"\nQuiz finished! Your score: {score}/{len(quiz)}")
        #quit
        elif  choice == "3":
            print("GoodBye!")
            break
        else:
            print("Wrong Choice!....Choose something from 1,2,3")

        

if __name__ == "__main__":
    main()