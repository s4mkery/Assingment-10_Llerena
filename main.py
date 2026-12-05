from nltk import tokenize, WordNetLemmatizer, PorterStemmer, FreqDist, corpus
import string
import nltk

with open('Text_1.txt', 'r', encoding='utf-8') as f:
    tx1 = f.read()

with open('Text_2.txt', 'r', encoding='utf-8') as f:
    tx2 = f.read()

with open('Text_3.txt', 'r', encoding='utf-8') as f:
    tx3 = f.read()

with open('Text_4.txt', 'r', encoding='utf-8') as f:
    tx4 = f.read()

texts = {
    1: tx1,
    2: tx2,
    3: tx3,
    4: tx4
}
stop_words = corpus.stopwords.words('english')
punctuation = string.punctuation

porter = PorterStemmer()
lemmatizer = WordNetLemmatizer()    

tx_ready={}

for nombre, raw_text in texts.items():
    
    tots = tokenize.word_tokenize(raw_text)

    tags = nltk.pos_tag(tots)

    filtered = [
        x.lower() for x in tots if x.lower() not in stop_words and x.isalnum()
    ]
    tx_lemmatized = [lemmatizer.lemmatize(w) for w in filtered]
    tx_stemmed = [porter.stem(w) for w in tx_lemmatized]

    dist = FreqDist(tx_stemmed)

    named_entities = nltk.ne_chunk(tags)
    num_entities = sum(1 for item in named_entities if isinstance(item, nltk.Tree))

    trigrams = list(nltk.ngrams(tx_stemmed,3))
    dist_ngrams = FreqDist(trigrams)

    tx_ready[nombre] = {
      'Top 20 words': dist.most_common(20),
      'Total entities': num_entities,
      'Trigrams': dist_ngrams.most_common(20)
    }

for name, data in tx_ready.items():
  print(f' TEXT {name}')

  print(f"\n Number of Named Entities: {data['Total entities']}\n")

  # 2. Top 20 Palabras Más Repetidas en 2 columnas
  print('--- Top 20 most common words')
  for element, counter in data['Top 20 words']:
    print(f' {element} : {counter}')

  print('\n--- Top 20 most frequent trigrams')
  for tri_tuple, counter in data['Trigrams']:
    print(f' {tri_tuple} : {counter}')

  print("\n\n")