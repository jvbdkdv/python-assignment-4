class DataAnalyser:
    def __init__(self, data):
        self.data = data
        self.result = {}

    def analyse(self):
        self.result = {"total_records": len(self.data)}

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"{self.__class__.__name__}: Анализ данных, {len(self.data)} записей"


class CountryAnalyser(DataAnalyser):
    def analyse(self):
        if not self.data:
            return

        total_students = len(self.data)

        countries = [row['country'] for row in self.data if 'country' in row]
        unique_countries = list(set(countries))

        counts = {}
        for country in unique_countries:
            counts[country] = len(list(filter(lambda x: x['country'] == country, self.data)))
        sorted_countries = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        self.result = {
            "total_students": total_students,
            "total_countries": len(unique_countries),
            "top_3": sorted_countries[:3],
            "all_countries": unique_countries
        }

    def print_results(self):
        print("==" * 20)
        print("COUNTRY ANALYSIS REPORT")
        print("==" * 20)
        super().print_results()
        print("==" * 20)