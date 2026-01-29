import argparse
from abuassembly.stats import assembly_stats

def main():
    parser = argparse.ArgumentParser(
        description="ABUASSEMBLY: Genome assembly QC tool"
    )
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Genome assembly FASTA file"
    )

    args = parser.parse_args()
    stats = assembly_stats(args.input)

    print("\nASSEMBLY QC REPORT")
    print("=" * 20)
    for k, v in stats.items():
        print(f"{k.replace('_',' ').title():20}: {v}")

if __name__ == "__main__":
    main()
