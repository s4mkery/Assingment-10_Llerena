# Assingment-10_Llerena
# Comparative Text Analysis with NLTK


**Project Objective:**  Analyze unstructured text data using Natural Language Processing (NLP) techniques to identify shared patterns, thematic subjects, and stylistic signatures across multiple documents. By evaluating token frequencies, named entities, and recurring word sequences, this analysis determines the overarching subject of the primary texts and assesses whether the author of the initial three documents also authored the fourth text.

## **NLTK modules used:** 
  
  * nltk.tokenize: Segmenting raw strings into word tokens (word_tokenize).

  
  * nltk.corpus: Loading baseline noise words to filter out (stopwords.words('english')).

  
  * nltk.stem: Morphological normalization using dictionary base forms (WordNetLemmatizer) and suffix-stripping heuristics (PorterStemmer).

  
  * nltk.tag & nltk.chunk: Morphosyntactic classification (pos_tag) and entity identification (ne_chunk).nltk.probability: Frequency calculations and ranked     occurrence tracking (FreqDist).
  
  * nltk.util: Extracting contiguous sequences of length n (ngrams).


## **Required Files:**
* Text_1.txt: First literary excerpt.

* Text_2.txt: Second literary excerpt.

* Text_3.txt: Third literary excerpt.

* Text_4.txt: Target text evaluated for authorship attribution and stylistic alignment.

## Methodology and Workflow
The pipeline processes all documents within a single consolidated loop to avoid redundant code, organized into three stages:
### 1. Tool and Resource Initialization:
Shared preprocessing objects were instantiated once in memory prior to file execution:
* Suffix reducer PorterStemmer().
* Vocabulary lemmatizer WordNetLemmatizer().
* Pre-loaded stopword set stopwords.words('english').
* Master tracking dictionary tx_ready = {} to store metrics per document.
### 2. Unified Pipeline Execution (for loop):
All four text files were iterated over sequentially, running the following steps in strict order:
* **Tokenization & POS Tagging:** Raw text was split into lexical units via word_tokenize and labeled with Penn Treebank syntactic tags via pos_tag.

* **Named Entity Recognition (NER):** `ne_chunk` evaluated the POS-tagged tuples, and valid entity nodes were counted by tallying instances of nltk.
Tree.

* **Filtering & Cleaning:** Words were lowercased and stripped of `stopwords.Applying`. `isalnum()` eliminated typographic quotes, dashes, and residual punctuation tokens.

* **Morphological Reduction:** Clean tokens passed through `lemmatize()` and then `stem()` to map inflected forms onto common stems.

* **N-grams & Frequency Distributions:** Word frequencies were computed using `FreqDist`. Trigrams were constructed using ngrams on the processed stems and evaluated in a second FreqDist.

* **Structured Storage:** The top 20 most frequent words, total named entity count, and top trigrams were saved into `tx_ready[name]`.

### 3. Formatted Output Generation:
A reporting loop traversed `tx_read`, using line breaks (\n) to produce a readable comparative report across all documents.

## Findings and Analytical Conclusions

### Subject Identification 
* **Thematic Consistency**: The top 20 tokens across the first three texts exhibit heavy thematic and lexical overlap. Core stems include `romeo` (5 occurrences in each text), `juliet` (4–7 occurrences), `verona` (2–5 occurrences), `love` (4 occurrences across all three), and `fate` (3–5 occurrences).
* **Shared Narrative Framework**: While minor stylistic variations exist (such as Text 3 incorporating speculative or dark descriptors like `cosmic` [7] and `eldritch` [5]), all three excerpts share the central tragedy, settings, and conflicts of William Shakespeare's *Romeo and Juliet* (referencing `capulet`, `montagu`, `feud`, and the city of Verona).
* **Entity Count Stability**: The count of recognized Named Entities remains within a tight, comparable range across the trio:
  * **Text 1**: 14 entities
  * **Text 2**: 23 entities
  * **Text 3**: 15 entities

### Authorship and Textual Comparison (Text 4)
* **Character & Lexical Disparity**: Text 4 introduces an entirely foreign set of recurring entities and nouns, led by `aldric` (32), `eye` (29), `cold` (20), `alysann` (19), `torran` (17), `shadow` (15), `dark` (15), and `sword` (13). It contains zero occurrences of Romeo, Juliet, Verona, or related terms.
* **Named Entity Disproportion**: Text 4 contains **183 Named Entities**, marking a radical structural divergence from the first three texts (which average ~17 entities each).
* **Trigram Divergence**: Trigram analysis reinforces the stylistic gap. Text 4 features recurring collocations like `('could', 'feel', 'eye')` [3], `('keep', 'ser', 'aldric')` [2], and `('breath', 'steam', 'cold')` [2]. None of these patterns, titles (`ser`), or motifs appear in Texts 1, 2, or 3.
* **Authorship Attribution**: Given the absence of shared n-grams, complete vocabulary shift, and differing narrative entities, there is no evidence that the author of Texts 1–3 wrote Text 4. Text 4 represents an independent, unrelated work of distinct authorship.
