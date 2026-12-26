# 🍽️ AI-Powered Restaurant Analytics Assistant

**Turning restaurant data into insights — with a little help from AI. **

Ever wondered what makes a restaurant stand out? Is it the food, pricing, customer ratings, or online delivery?

I built this project to explore those questions using real-world restaurant data, interactive visualizations, and an AI-powered assistant.

It's not just about making charts look good. It's about making data actually tell a story.


## What's Inside?

Here's what this project can do:

-  **Interactive Dashboard** – Explore restaurant data through KPIs, charts, and filters.
-  **City Analysis** – Discover which cities have the highest restaurant presence.
-  **Cuisine Insights** – Explore popular cuisines and customer preferences.
-  **Rating Analysis** – Understand restaurant ratings across different price ranges.
-  **Delivery Insights** – Compare restaurants offering online delivery.
-  **Top Restaurants** – Find restaurants with the highest customer votes.
-  **AI Assistant** – Ask questions in plain English and get answers based on the dataset.

##  The Tech Stack

Tools I used to bring this project to life:

| Technology | What I used it for |
|---|---|
| Python | Core programming |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| Groq API | AI-powered chatbot |
| Git & GitHub | Version control and portfolio |

##  A Quick Look at the Project

A few snapshots from the project. 

### 1. Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### 2. Restaurant Analytics
![Restaurant Analytics](screenshots/restaurant_analytics.png)

### 3. More Restaurant Insights
![Restaurant Analytics 2](screenshots/restaurant_analytics_2.png)

### 4. Meet the AI Assistant
![AI Assistant](screenshots/ai_assistant.png)

### 5. AI in Action
![AI Assistant Response](screenshots/ai_assistant_response.png)

##  The AI Part — What Makes It Interesting?

I integrated a conversational AI assistant using the Groq API and the `openai/gpt-oss-20b` model.

Instead of manually searching through statistics, users can ask questions like:

- Which city has the most restaurants?
- What are the most popular cuisines?
- Which price range has the highest average rating?
- What insights can restaurant owners get from this data?

The assistant uses summarized statistics from the actual dataset to generate its responses.

**The idea:** Make data exploration feel more like a conversation than a technical task.

##  Project Structure

```text
AI_Restaurant_Analytics_Assistant/
│
├── data/
├── notebooks/
├── src/
│   └── app.py
├── outputs/
├── screenshots/
├── README.md
├── requirements.txt
├── .gitignore

```

##  Want to Run It?

You can run this project locally too!

**1. Clone the repository**

```bash
git clone https://github.com/shanuanalytics/AI-Restaurant-Analytics-Assistant.git
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Add your Groq API key**

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own Groq API key. Never upload your `.env` file to GitHub.


**4. Launch the dashboard**

```bash
python -m streamlit run src/app.py
```

And you're in! 

##  A Small Security Note

The API key is stored locally in `.env`. Never upload your actual API key or virtual environment to GitHub.

##  What I Learned

Building this project helped me get more hands-on experience with:

- Cleaning and exploring real-world datasets.
- Turning raw data into meaningful business insights.
- Building interactive dashboards using Streamlit.
- Integrating an LLM-powered assistant into a Python application.
- Organizing a project for GitHub and portfolio presentation.

##  About Me

Hey! I'm **Shanu Singh aka Shanvi**, a Mathematics graduate interested in Data Analytics, Python, SQL, and solving real-world problems through data.

Currently learning, building, experimenting, and turning small projects into bigger skills.

**Always curious. Always building. **

