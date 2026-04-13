import importlib
import types
from typing import Optional


def check_package(name: str, fonction: str) -> Optional[types.ModuleType]:
    try:
        module = importlib.import_module(name)
        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {name} ({version}) - {fonction} ready")
        return module
    except ImportError:
        print(f"[MISSING] {name}")
        return None


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    pandas = check_package("pandas", "Data manipulation")
    numpy = check_package("numpy", "Numerical computation")
    matplotlib = check_package("matplotlib", " Network access ready")

    if not (pandas and numpy and matplotlib):
        print("\nMissing dependencies!\n")
        print("pip install -r requirements.txt")
        print("poetry install")
        return

    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")

    np = numpy
    pd = pandas

    plt = importlib.import_module("matplotlib.pyplot")

    data = np.random.randn(1000)

    df = pd.DataFrame(data, columns=["values"])

    print("Generating visualization...")

    plt.hist(df["values"], bins=30)
    plt.savefig("matrix_analysis.png")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
