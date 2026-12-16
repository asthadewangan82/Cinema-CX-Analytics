import pandas as pd
import numpy as np
import random
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

np.random.seed(42)
random.seed(42)

n_rows = 1000
cities = ['Bengaluru', 'Mumbai', 'Delhi NCR', 'Hyderabad', 'Pune']
theaters = ['PVR', 'INOX', 'Cinepolis']
formats = ['2D', '3D', 'IMAX 3D']
seat_zones = ['Front Row', 'Side Wing', 'Middle Center', 'Back Row', 'Recliner']

data = []

for i in range(1, n_rows + 1):
    city = random.choice(cities)
    theater = random.choice(theaters)
    fmt = np.random.choice(formats, p=[0.45, 0.35, 0.20])
    seat = np.random.choice(seat_zones, p=[0.15, 0.20, 0.35, 0.20, 0.10])
    
    base_price = {'2D': 250, '3D': 380, 'IMAX 3D': 550}[fmt]
    seat_multiplier = {'Front Row': 0.8, 'Side Wing': 0.9, 'Middle Center': 1.0, 'Back Row': 1.1, 'Recliner': 1.8}[seat]
    ticket_price = int(base_price * seat_multiplier + random.randint(-20, 30))
    
    if seat == 'Front Row' and fmt in ['3D', 'IMAX 3D']:
        rating = np.random.choice([1, 2, 3], p=[0.5, 0.35, 0.15])
        review = random.choice([
            "Terrible neck pain from front row and 3D glasses felt blurry.",
            "Too close to the screen, 3D effect was straining my eyes badly.",
            "Worst seat for a 3D movie, screen looked dark and distorted.",
            "Sound was great but front seat completely ruined the 3D viewing angle."
        ])
        issue_tag = "Viewing Angle & Eye Strain"
        
    elif seat == 'Side Wing' and fmt in ['3D', 'IMAX 3D']:
        rating = np.random.choice([2, 3, 4], p=[0.4, 0.45, 0.15])
        review = random.choice([
            "Side angle reduced the 3D depth significantly, disappointing.",
            "Screen brightness drops when sitting on the extreme side wing.",
            "Decent sound, but side seats are not worth the high 3D ticket price.",
            "3D glasses had annoying glare from the side exit lights."
        ])
        issue_tag = "Low Brightness / Glare"
        
    elif seat in ['Middle Center', 'Back Row', 'Recliner'] and fmt == 'IMAX 3D':
        rating = np.random.choice([4, 5], p=[0.25, 0.75])
        review = random.choice([
            "Mind-blowing IMAX 3D visuals and crystal clear Dolby sound!",
            "Middle center seat gave the best immersive 3D experience ever.",
            "Worth every rupee! Recliner comfort with crisp 3D projection.",
            "Best theater experience in town, zero blur and amazing depth."
        ])
        issue_tag = "No Issue"
        
    elif seat == 'Front Row' and fmt == '2D':
        rating = np.random.choice([2, 3], p=[0.6, 0.4])
        review = random.choice([
            "Front row is uncomfortable for the neck, though picture was clear.",
            "Affordable ticket, okay for 2D, but still too close to screen.",
            "Good audio, average comfort due to front row seating."
        ])
        issue_tag = "Seat Comfort"
        
    else:
        rating = np.random.choice([3, 4, 5], p=[0.2, 0.5, 0.3])
        review = random.choice([
            "Smooth booking, clean hall, and great audio-visual quality.",
            "Good overall experience, snacks were a bit overpriced though.",
            "Comfortable back row seats and sharp screen brightness.",
            "Value for money 2D show, will definitely visit again."
        ])
        issue_tag = "No Issue" if rating >= 4 else "Pricing / Misc"

    data.append([f"REV_{i:04d}", city, theater, fmt, seat, ticket_price, rating, review, issue_tag])

columns = ['Review_ID', 'City', 'Theater_Chain', 'Format', 'Seat_Zone', 'Ticket_Price', 'Rating', 'User_Review', 'Primary_Issue']
df = pd.DataFrame(data, columns=columns)

analyzer = SentimentIntensityAnalyzer()
df['AI_Sentiment_Score'] = df['User_Review'].apply(lambda x: analyzer.polarity_scores(x)['compound'])

def categorize_sentiment(score):
    if score >= 0.05:
        return 'Positive'
    elif score <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['AI_Sentiment'] = df['AI_Sentiment_Score'].apply(categorize_sentiment)
df['Value_Score'] = round((df['Rating'] / df['Ticket_Price']) * 100, 2)

df.to_csv('cinema_cx_cleaned.csv', index=False)
print("Success! 'cinema_cx_cleaned.csv' generated.")
