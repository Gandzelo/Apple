from flask import Flask , render_template, request, redirect
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

db = mysql.connector.connect(
    host = "127.0.0.1",
    user = "root",
    password = "root@Admin1",
    database = "appledata"
)

mycursor = db.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS APPLEDATA")
mycursor.execute("USE appledata")


mycursor.execute("""
    CREATE TABLE IF NOT EXITS data(
        id INT AUTO-INCREMENT PRIMARY KEY,
        username VARCHAR(10)
        email VARCHAR(10),
        password VARCHAR(10)
                
    )
                 
""")
db.commit()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/signup" , methods = ["GET" , "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        sql = """
             INSERT INTO data(username,email,password)
             VALUES(%s, %s, %s)
        """
        values = (username, email, password)
        mycursor.execute(sql.values)
        db.commit()

        return render_template("signup.html")

@app.route("/login" , methods = ["GET" , "POST"])
def login():
    if request.method == "POST":
        
        email = request.form["email"]
        password = request.form["password"]

        sql = """
             SELECT * FROM data
             WHERE email=%s AND password=%s
         """
        values= (email , password)

        mycursor.execute(sql.values)
        user = mycursor.fetchone()

        if user:
            return redirect("index")
        else:
            message = "Invalid credentials. Try again"


df = pd.read_csv("Apple_data.csv")

df = pd.read_csv("Apple_data.csv")
kwh_cols = ['Year1_kwh' , 'Year2_kwh' ,'Year3_kwh' , 'Year4_kwh', 'Year5_kwh'   ]
co2_cols= ['Year1_co2e'  ,'Year2_co2e','Year3_co2e', 'Year4_co2e' , 'Year5_co2e' ]

df['Totalkwh']= df['Totalkwh_cols'].sum()
df['TotalCO2']= df['TotalCO2_cols'].sum()

totalkwh = df ['Totalkwh'].sum
totalCO2 = df ['TotalCO2'].sum

year_totals = [df[col].sum() for col in kwh_cols]

plt.figure()
plt.title("Electricity used over 5 years")
plt.plot(["Y1" , 'Y2' , 'Y3' , 'Y4' , 'Y5'])
plt.xlabel("Year")
plt.ylabel("Electricity")
plt.savefig("static/graphs/trend.png")
plt.close()

plt.figure()
plt.title("Graph of kwh versus CO2 ")
plt.plot(df["Totalkwh"] , df['TotalCO2'])
plt.xlabel("Total kwh")
plt.ylabel("Total CO2")
plt.savefig("static/graphs/trend.png")
plt.close()

if __name__ == "__main__":
    app.run(debug=True)


    





