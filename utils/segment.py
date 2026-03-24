from nltk.tokenize import sent_tokenize
import nltk
nltk.data.path.append("/Users/venkatadheeraj/nltk_data")


def split_text(text):
    sentences = sent_tokenize(text)

    return sentences[:5]  # Limit to first 5 sentences for simplicity
