**Objective and dataset**:

The main goal of the project is to build a machine learning based web application for estimating the possible price of a house in a city or state.

In this project, We used Ankush Panday's india_housing_prices.csv dataset which has 2.5 lakh rows and 23 columns.

There are following attributes in the dataset:
          1.ID
          2.State
          3.City
          4.Locality
          5.Property_Type
          6.BHK
          7.Size_in_SqFt
          8.Price_in_Lakhs
          9.Price_per_SqFt
          10.Year_Built
          11.Furnished_Status
          12.Floor_No
          13.Total_Floors
          14.Age_of_Property
          15.Nearby_Schools
          16.Nearby_Hospitals
          17.Public_Transport_Accessibility
          18.Parking_Space
          19.Security
          20.Amenities
          21.Facing
          22.Owner_Type
          23.Availability_Status


  
**Input and output features**:

We consider multiple input features, i.e., the requirements that would be given by the user as per their need.

For the output feature, only one feature is output which is the predicted price of the house which helps the user to understand what would be estimated cost on that particular area.

**Input Features:**

      State
      City
      Property_Type
      BHK
      Security
      Parking_Space
      Size_in_SqFt
      
**Output Feature:**
      Price_in_Lakhs



**Tech Stack Used**

In this project, we develop a web application as well as train a ML model. So the project consists of Frontend, Backend, Machine Learning algorithm and also deployment of the application.

**Frontend:**

**HTML** - HTML creates the web form and result page where users enter property details and view the predicted price.

**CSS** - CSS styles the page layout, spacing, and buttons so the form looks clean and easy to use in a browser.

**JavaScript** - Handles the interaction like checking valid inputs.

**Backend**

**pickle** - Saves the trained ML model.

**Flask** - Connects the web page to python code of the ML model.

Deployment - The trained ML model is saved using pickle and loaded inside the Flask application so predictions run directly from the web app.



**ML Libraries and Algorithm:**

**Pandas**       : Helps load the dataset table, clean out duplicate rows, pick the columns we need.

**Numpy**        : Handles basic number and math.

**Scikit-learn** : Splits the data for training and testing, gives us the LinearRegression model.

**Matplotlib**   : Helps visually understand patterns in data and relation of different input features with the output.

**Seaborn**      : Makes nicer, cleaner charts on top of Matplotlib.

**Linear Regression** : Linear Regression is our first simple model that looks at a house's details and tries to guess its price by following a straight-line pattern.



**Evaluation Metrics**

For the testing of how well the algorithm works, we use the following metrics.
      R2 Score
      MAE
      MSE
      RMSE
