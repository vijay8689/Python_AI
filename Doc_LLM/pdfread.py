import PyPDF2
from transformers import pipeline
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))


# Function to extract text from a PDF file
def extract_text_from_pdf(file_path):
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        
        text = ''
        for page in reader.pages:
            text += page.extract_text()

        return text

def chunk_text(text, max_length=1024):
    # Simple chunking by character count (not perfect for tokens, but works for most cases)
    return [text[i:i+max_length] for i in range(0, len(text), max_length)]

# OpenAI-based summarization
def summarize_with_openai(text):
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'system', 'content': 'You are an expert summarizer. Provide concise summaries.'},
            {'role': 'user', 'content': f'Summarize the following text in 2-3 sentences:\n\n{text}'}
        ],
        max_tokens=150,
        temperature=0.5
    )
    return response.choices[0].message.content

# OpenAI-based question answering
def answer_question_with_openai(question, context):
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'system', 'content': 'You are an expert at answering questions based on provided context.'},
            {'role': 'user', 'content': f'Answer the following question based on the context:\n\nContext: {context}\n\nQuestion: {question}'}
        ],
        max_tokens=150,
        temperature=0.5
    )
    return response.choices[0].message.content

# Replace 'your_file.pdf' with the path to your PDF file
#pdf_text = extract_text_from_pdf('C:\\Users\\admin\\Downloads\\file-sample_150kB.pdf')
pdf_text = extract_text_from_pdf('C:\\Users\\admin\\Downloads\\Core-java-material.pdf')

# Print the extracted text
#print(pdf_text)

# Choose which model to use: 'transformers' or 'openai'
USE_OPENAI = True  # Set to True to use OpenAI, False to use local transformers models

if not USE_OPENAI:
    # Load the summarization pipeline with a pre-trained model
    summarizer = pipeline('summarization', model='sshleifer/distilbart-cnn-12-6')
    # Load the question-answering pipeline
    qa_pipeline = pipeline('question-answering', model='distilbert/distilbert-base-cased-distilled-squad')

# Split the text into manageable chunks
chunks = chunk_text(pdf_text, max_length=1024)

# Summarize each chunk and combine the results
summaries = []
for chunk in chunks:
    if USE_OPENAI:
        summary_text = summarize_with_openai(chunk)
    else:
        summary = summarizer(chunk, max_length=130, min_length=30, do_sample=False)
        summary_text = summary[0]['summary_text']
    summaries.append(summary_text)

# Print the combined summary
#print(" ".join(summaries))

# Function to get information from the summary using a question
def get_information_from_summary(question, summary_text):
    if USE_OPENAI:
        return answer_question_with_openai(question, summary_text)
    else:
        result = qa_pipeline(question=question, context=summary_text)
        return result['answer']

# Example usage:
summary_text = " ".join(summaries)
question = "who invented  java"
answer = get_information_from_summary(question, summary_text)
print(f"Q: {question}\nA: {answer}")

