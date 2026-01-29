from Bio import SeqIO
from statistics import mean

def assembly_stats(fasta_file):
    lengths = []
    gc_count = 0
    n_count = 0
    total_bases = 0

    for record in SeqIO.parse(fasta_file, "fasta"):
        seq = record.seq.upper()
        length = len(seq)

        lengths.append(length)
        total_bases += length
        gc_count += seq.count("G") + seq.count("C")
        n_count += seq.count("N")

    lengths.sort(reverse=True)

    # N50 & L50
    cumulative = 0
    n50 = 0
    l50 = 0
    for i, length in enumerate(lengths):
        cumulative += length
        if cumulative >= total_bases / 2:
            n50 = length
            l50 = i + 1
            break

    return {
        "contigs": len(lengths),
        "total_length": total_bases,
        "min": min(lengths),
        "max": max(lengths),
        "mean": round(mean(lengths), 2),
        "n50": n50,
        "l50": l50,
        "gc": round((gc_count / total_bases) * 100, 2),
        "n_percent": round((n_count / total_bases) * 100, 4)
    }
