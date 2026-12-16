**Objective and Dataset:**

The main goal of the project is to build a machine learning based web application for estimating the median house value in a particular area.

In this project, we use the California Housing dataset available in Scikit-learn, which has 20,640 rows and 9 columns when the input features and target variable are combined. The dataset is based on the 1990 California census data.

There are following attributes in the dataset:

- MedInc
- HouseAge
- AveRooms
- AveBedrms
- Population
- AveOccup
- Latitude
- Longitude
- MedHouseVal

**Input and Output Features:**

We consider multiple input features, i.e., the details of housing and location that would be given by the user.

For the output feature, only one feature is output which is the predicted median house value that helps the user understand the estimated housing cost in that particular area.

**Input Features:**

- MedInc
- HouseAge
- AveRooms
- AveBedrms
- Population
- AveOccup
- Latitude
- Longitude

**Output Feature:**

- MedHouseVal

The output value is represented in units of 100,000 US dollars.

**Tech Stack Used**

In this project, we develop a web application as well as train a ML model. So the project consists of Frontend, Backend, Machine Learning algorithm and also deployment of the application.

**Frontend:**

**HTML** - HTML creates the web form and result page where users enter housing details and view the predicted price.

**CSS** - CSS styles the page layout, spacing, and buttons so the form looks clean and easy to use in a browser.

**JavaScript** - Handles the interaction like checking valid inputs.

**Backend:**

**pickle** - Saves the trained ML model.

**FastAPI** - Connects the web page to python code of the ML model.

**Deployment** - The trained ML model is saved using pickle and loaded inside the FastAPI application so predictions run directly from the web app.

**ML Libraries and Algorithm:**

**Pandas** : Helps load the dataset table, clean out duplicate rows, pick the columns we need.

**Numpy** : Handles basic number and math.

**Scikit-learn** : Provides the California Housing dataset, splits the data for training and testing, gives us the LinearRegression model.

**Matplotlib** : Helps visually understand patterns in data and relation of different input features with the output.

**Seaborn** : Makes nicer, cleaner charts on top of Matplotlib.

**Linear Regression** : Linear Regression is our first simple model that looks at housing details and tries to estimate the median house value by learning a linear relationship.

**Evaluation Metrics**

For the testing of how well the algorithm works, we use the following metrics.

- R2 Score
- MAE
- MSE
- RMSE

**Live Demo**
The House Price Prediction application is successfully deployed on Render.

Users can enter housing details and receive instant predictions from the trained ML model.

**Live Website:** [Click here to access the application](https://house-price-prediction-g8qv.onrender.com)
