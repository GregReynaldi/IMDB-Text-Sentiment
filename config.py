import re

stop_words = [
    'a', 'about', 'above', 'after', 'again', 'against', 'all', 'am', 'an', 'and', 'any', 'are', 'as', 'at', 
    'be', 'because', 'been', 'before', 'being', 'below', 'between', 'both', 'but', 'by', 'can', 'could', 
    'did', 'do', 'does', 'doing', 'down', 'during', 'each', 'few', 'for', 'from', 'further', 'had', 'has', 
    'have', 'having', 'he', "he'd", "he'll", "he's", 'her', 'here', "here's", 'hers', 'herself', 'him', 
    'himself', 'his', 'how', "how's", 'i', "i'd", "i'll", "i'm", "i've", 'if', 'in', 'into', 'is', 'it', 
    "it's", 'its', 'itself', "let's", 'me', 'more', 'most', 'my', 'myself', 'of', 'off', 'on', 'once', 
    'only', 'or', 'other', 'ought', 'our', 'ours', 'ourselves', 'out', 'over', 'own', 'same', 'she', 
    "she'd", "she'll", "she's", 'should', 'so', 'some', 'such', 'than', 'that', "that's", 'the', 'their', 
    'theirs', 'them', 'themselves', 'then', 'there', "there's", 'these', 'they', "they'd", "they'll", 
    "they're", "they've", 'this', 'those', 'through', 'to', 'too', 'under', 'until', 'up', 'very', 'was', 
    'we', "we'd", "we'll", "we're", "we've", 'were', 'what', "what's", 'when', "when's", 'where', 
    "where's", 'which', 'while', 'who', "who's", 'whom', 'why', "why's", 'with', 'would', 'you', 
    "you'd", "you'll", "you're", "you've", 'your', 'yours', 'yourself', 'yourselves', 'furthermore', 
    'hence', 'indeed', 'moreover', 'nonetheless', 'therefore', 'thus', 'whereas', 'whilst', 'already', 
    'also', 'always', 'anyhow', 'anyone', 'anything', 'anyway', 'anywhere', 'became', 'become', 
    'becomes', 'becoming', 'beside', 'besides', 'else', 'elsewhere', 'enough', 'etc', 'even', 'ever', 
    'every', 'everyone', 'everything', 'everywhere', 'first', 'former', 'formerly', 'henceforth', 
    'hereafter', 'hereby', 'herein', 'hereupon', 'ie', 'inc', 'ltd', 'meanwhile', 'namely', 'next', 
    'now', 'nowhere', 'often', 'otherwise', 'perhaps', 'rather', 're', 'see', 'seem', 'seemed', 
    'seeming', 'seems', 'several', 'since', 'somehow', 'someone', 'something', 'sometime', 
    'sometimes', 'somewhere', 'still', 'thence', 'thereafter', 'thereby', 'therein', 'thereupon', 
    'thither', 'towards', 'un', 'upon', 'via', 'viz', 'well', 'whence', 'whenever', 'whereafter', 
    'whereas', 'whereby', 'wherein', 'whereupon', 'wherever', 'whether', 'whither', 'whoever', 'within'
]

def cleaning(text) : 
    text = text["review"].lower()
    text = re.sub(pattern = r"<br\s*/?>", repl = " ", string = text)
    for pattern in [",", r"\.", "!", r"\?", ":", r"\(", r"\)", "-"] : 
        text = re.sub(pattern = pattern, repl = " ", string = text)
    text = re.sub(pattern = "\s\"", repl = " ", string = text)
    text = re.sub(pattern = "\s\'", repl = " ", string = text)
    text = re.sub(pattern = "\"\s", repl = " ", string = text)
    text = re.sub(pattern = "\'\s", repl = " ", string = text)

    text = re.sub(pattern = "\s+", repl = " ", string = text)
    text = text.strip()
    return text