import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RecommendationSystem:

    def __init__(self, csv_file):

        self.df = pd.read_csv(csv_file)

        cv = CountVectorizer(stop_words='english')

        vectors = cv.fit_transform(self.df['tags'])

        self.similarity = cosine_similarity(vectors)

    def recommend(self, product_name):

        product_name = product_name.lower()

        matched = self.df[
            self.df['name'].str.lower().str.contains(product_name)
        ]

        if matched.empty:
            return []

        idx = matched.index[0]

        distances = list(enumerate(self.similarity[idx]))

        products = sorted(
            distances,
            reverse=True,
            key=lambda x: x[1]
        )

        recommended = []

        for i in products[1:7]:

            item = self.df.iloc[i[0]]

            recommended.append({
                "name": item['name'],
                "category": item['category'],
                "price": item['price'],
                "rating": item['rating'],
                "img": item['img']
            })

        return recommended