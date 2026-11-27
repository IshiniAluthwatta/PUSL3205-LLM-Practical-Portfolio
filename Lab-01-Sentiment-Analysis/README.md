# Lab 01 - Sentiment Analysis Using Traditional Machine Learning

## Module Information

- Module Code: PUSL3205
- Module Name: Large Language Models and Generative AI
- Laboratory: 01
- Environment: Google Colab
- Programming Language: Python

## 1. Objective

The objective of this practical is to explore basic Natural
Language Processing techniques and apply traditional machine
learning to classify reviews into positive and negative sentiments.

## 2. Dataset

The UCI Sentiment Labelled Sentences dataset was used.

Dataset source:
https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences

The dataset contains labelled reviews from Amazon, IMDb and Yelp.

## 3. Technologies and Libraries

- Python 3.13.18
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn
- Google Colab

## 4. Implementation

The practical covers the following activities:

- Dataset loading and validation
- Text preprocessing
- Duplicate record investigation and removal
- Exploratory data analysis
- Word-frequency analysis
- Stratified training and testing split
- Bag-of-Words feature extraction
- Logistic Regression model training
- Model performance evaluation
- Confusion matrix analysis
- Prediction using new review sentences

## 5. Dataset Preparation Results

| Measurement | Result |
|---|---:|
| Original records | 3000 |
| Removed duplicate records | 28 |
| Final unique reviews | 2972 |
| Positive reviews | 1486 |
| Negative reviews | 1486 |
| Training records | 2377 |
| Testing records | 595 |
| Vocabulary size | 4528 |

## 6. Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 83.19% |
| Precision | 83.62% |
| Recall | 82.49% |
| F1-score | 83.05% |
| Correct predictions | 495 |
| Incorrect predictions | 100 |

Precision, recall and F1-score refer to the positive class.

## 7. Additional Prediction Tests

| Measurement | Result |
|---|---:|
| Total test cases | 7 |
| Passed | 5 |
| Failed | 2 |
| Test pass rate | 71.43% |
| Exact dataset matches | 0 |

The additional tests identified limitations involving
negation and sarcasm.

## 8. Observations and Limitations

The model achieved reasonable classification performance.
However, the Bag-of-Words approach has limitations in
understanding word order and contextual meaning.

Further observations and examples are documented in the notebook.

## 9. Learning Outcomes

[Student to summarise the knowledge and practical skills
genuinely gained during this laboratory.]

## 10. Execution Instructions

1. Download the dataset from the UCI repository.
2. Extract the dataset ZIP file.
3. Open the Jupyter Notebook in Google Colab.
4. Upload the three labelled text files to /content/.
5. Select Runtime > Run all.

## 11. Practical Evidence

- [Executed Jupyter Notebook](notebook/Lab_01_Sentiment_Analysis.ipynb)
- [Execution Screenshots](screenshots/)

## 12. Future Improvements

Potential improvements include TF-IDF, n-gram features,
alternative classification algorithms, cross-validation
and transformer-based sentiment classification.

## 13. Assistance and References

[Record the actual technical and AI assistance received
in accordance with the assessment guidelines.]