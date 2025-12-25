import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: URL of the website to scrape
url = "https://realpython.github.io/fake-jobs/"

# Step 2: Send request to website
response = requests.get(url)

# Step 3: Check if request was successful
if response.status_code == 200:
    print("Website accessed successfully")
else:
    print("Failed to retrieve website")

# Step 4: Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Step 5: Find all job cards
job_cards = soup.find_all("div", class_="card-content")

# Step 6: Create empty lists to store data
job_titles = []
companies = []
locations = []
skills = []

# Step 7: Extract data from each job card
for job in job_cards:
    title = job.find("h2", class_="title").text.strip()
    company = job.find("h3", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()
    skill = job.find("p", class_="is-small").text.strip()

    job_titles.append(title)
    companies.append(company)
    locations.append(location)
    skills.append(skill)

# Step 8: Create DataFrame
df = pd.DataFrame({
    "Job Title": job_titles,
    "Company": companies,
    "Location": locations,
    "Skills": skills
})

# Step 9: Save data to CSV
df.to_csv("CodeAlpha_DataVisualization\job_data.csv", index=False)

print("Data scraping completed and saved to job_data.csv")

# print(df)
