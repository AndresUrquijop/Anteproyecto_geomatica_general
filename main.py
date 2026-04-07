from src.preprocess import load_data
from src.model import train

def main():
    df = load_data()
    model = train(df)

    print("Modelo entrenado correctamente")

if __name__ == "__main__":
    main()