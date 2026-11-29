# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details
This model was created by Cindy Pageler on November 29, 2026. It's a Random Forest classifier from scikit-learn. For hyperparameters, I used random_state=0 and all of the other settings were left at defaults. Reference: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
## Intended Use
This model's intended use is for predicting whether a person makes over $50k based on census data: age, workclass, fnlgt(census weight), education, education num, marital status, occupation, relationship, race, sex, capital gain, capital loss, hours per week, native country. This model's intended users are students who are interested in the learning and practice of machine learning. It is not intended for real world application. 
## Training Data
I used the provided 1994 US Census data from the Udacity Machine Learning DevOps course. The data has 32,561 rows and 80%, which accounts for about 26,048 rows, was used for training.
## Evaluation Data
Testing used 20% of the data or about 6,513 rows.
## Metrics
The metrics used were precision 0.7203, recall 0.6275, and F1 score 0.6707. For precision, the model is correct at predicting when a person makes over $50k about 72% of the time. For recall, the model was able to find 63% of the people who made over $50k from the testing data. For F1, it balances the precision and recall into one score which is 0.6707.
## Ethical Considerations
The 1994 Census data collected a larger proportion of a certain demographic, white and male. This means the model had less data to learn from the other groups. It implies bias since it had a smaller sample to learn about the other groups which may affect accuracy for those groups. 
## Caveats and Recommendations
The Census data from 1994 is very old and cannot give a realistic comparison to today's population. Many common jobs that exist now, did not exist then or not as widely, like data analyst. Also, because of inflation, $50k does not reflect the same level of income as intended in the 1994 census data. The recommendation would be to use current Census data. 