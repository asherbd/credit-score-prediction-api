# credit-score-prediction-api

Credit Score Classification using Machine Learning and Flask REST API.




\# Credit Score Prediction API



A Machine Learning-based Credit Score Classification project using Flask REST API.



\## Project Overview



This project predicts a customer's credit score based on financial and credit-related information using a trained Machine Learning model.



The model classifies customers into three categories:



\- Poor

\- Standard

\- Good



\## Technologies Used



\- Python

\- Pandas

\- NumPy

\- Scikit-learn

\- Flask

\- Pickle

\- Git \& Git LFS



\## Project Structure



```text

credit-score-prediction-api/

│

├── app.py

├── credit\_score\_model.pkl

├── requirements.txt

├── .gitignore

└── .gitattributes

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/asherbd/credit-score-prediction-api.git

```



Go to the project directory:



```bash

cd credit-score-prediction-api

```



Create a virtual environment:



```bash

python -m venv env

```



Activate the environment:



```bash

env\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## Run the API



```bash

python app.py

```



API will run at:



```text

http://127.0.0.1:5000

```



\## API Endpoint



\*\*POST\*\* `/predict`



Full URL:



```text

http://127.0.0.1:5000/predict

```



\## Sample JSON Request



```json

{

&#x20;   "Age": 40,

&#x20;   "Occupation": "Mechanic",

&#x20;   "Annual\_Income": 44386.47,

&#x20;   "Monthly\_Inhand\_Salary": null,

&#x20;   "Num\_Bank\_Accounts": 10,

&#x20;   "Num\_Credit\_Card": 6,

&#x20;   "Interest\_Rate": 26,

&#x20;   "Num\_of\_Loan": 9,

&#x20;   "Delay\_from\_due\_date": 34,

&#x20;   "Num\_of\_Delayed\_Payment": 23.0,

&#x20;   "Changed\_Credit\_Limit": 6.95,

&#x20;   "Num\_Credit\_Inquiries": 12.0,

&#x20;   "Credit\_Mix": "Bad",

&#x20;   "Outstanding\_Debt": 1275.46,

&#x20;   "Credit\_Utilization\_Ratio": 25.5379885046,

&#x20;   "Credit\_History\_Age": 110.0,

&#x20;   "Payment\_of\_Min\_Amount": "Yes",

&#x20;   "Total\_EMI\_per\_month": 298.8485302848,

&#x20;   "Amount\_invested\_monthly": 50.6202868469,

&#x20;   "Payment\_Behaviour": "High\_spent\_Medium\_value\_payments",

&#x20;   "Monthly\_Balance": 270.9184328683,

&#x20;   "Month\_Num": 4,

&#x20;   "Type\_of\_Loan\_Count": 9,

&#x20;   "Debt\_to\_Income": 0.344823997

}

```



\## Sample Response



```json

{

&#x20;   "prediction": "Poor"

}

```



\## Author



\*\*Apple Mahmud\*\*



GitHub: https://github.com/asherbd



