from analytics.file_manager import FileManager
from analytics.data_loader import DataLoader
from analytics.analyser import CountryAnalyser
from analytics.result_saver import ResultSaver
from analytics.report import Report

def main():
    FILE_NAME = 'students.csv'
    OUTPUT_FILE = 'output/result.json'

    try:
        fm = FileManager(FILE_NAME)
        fm.check_file()
        fm.create_output_folder()

        dl = DataLoader(FILE_NAME)
        dl.load()

        analyser = CountryAnalyser(dl.students)
        print(analyser)  # Проверка __str__

        saver = ResultSaver(analyser.result, OUTPUT_FILE)

        report = Report(analyser, saver)
        report.generate()

    except Exception as e:
        print(f"Критическая ошибка: {e}")


if __name__ == "__main__":
    main()
