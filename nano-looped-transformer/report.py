"""Render static SVG charts directly from recorded Nano run directories."""
import argparse
import csv
import html
import json
from pathlib import Path


def read_csv(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def plot(path, runs, x_label, y_label):
    width, height = 760, 420
    left, top, right, bottom = 72, 30, 730, 300
    all_points = [p for _, points in runs for p in points]
    if not all_points:
        raise ValueError("No plot data")
    xmin = min(x for x, _ in all_points)
    xmax = max(x for x, _ in all_points)
    ymin = min(y for _, y in all_points)
    ymax = max(y for _, y in all_points)
    if xmax == xmin:
        xmax = xmin + 1
    padding = max((ymax-ymin)*.08, .01)
    ymin, ymax = ymin-padding, ymax+padding
    X = lambda x: left+(x-xmin)/(xmax-xmin)*(right-left)
    Y = lambda y: bottom-(y-ymin)/(ymax-ymin)*(bottom-top)
    colors = ["hsl(233, 100%, 58%)", "#475569", "#ad5036", "#7253a2", "#52769c", "#926d22"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(y_label+" versus "+x_label)}">',
           '<rect width="100%" height="100%" fill="#fff"/>',
           '<g font-family="system-ui,sans-serif" font-size="12" fill="#334155">']
    for i in range(5):
        x = xmin+(xmax-xmin)*i/4
        y = ymin+(ymax-ymin)*i/4
        out.append(f'<path d="M{left} {Y(y):.2f}H{right}" stroke="#e2e8f0"/>')
        out.append(f'<text x="{left-10}" y="{Y(y)+4:.2f}" text-anchor="end">{y:.3f}</text>')
        out.append(f'<text x="{X(x):.2f}" y="{bottom+20}" text-anchor="middle">{x:.3g}</text>')
    out.append(f'<path d="M{left} {top}V{bottom}H{right}" fill="none" stroke="#94a3b8"/>')
    out.append(f'<text x="{(left+right)/2}" y="{bottom+43}" text-anchor="middle">{html.escape(x_label)}</text>')
    out.append(f'<text x="17" y="{(top+bottom)/2}" text-anchor="middle" transform="rotate(-90 17 {(top+bottom)/2})">{html.escape(y_label)}</text>')
    for i, (label, points) in enumerate(runs):
        color = colors[i % len(colors)]
        dash = ' stroke-dasharray="5 3"' if (i//len(colors))%2 else ""
        coords = " ".join(f"{X(x):.2f},{Y(y):.2f}" for x,y in points)
        out.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="2.2" fill="none"{dash}/>')
        for x, y in points:
            out.append(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="2.4" fill="{color}"/>')
        col, row = i % 2, i//2
        lx, ly = left+col*330, bottom+66+row*18
        out.append(f'<path d="M{lx} {ly-4}h22" stroke="{color}" stroke-width="2.2"{dash}/><text x="{lx+28}" y="{ly}">{html.escape(label[:38])}</text>')
    # Expand the viewBox for long legends.
    height = max(height, bottom+85+18*((len(runs)+1)//2))
    out[0] = out[0].replace("760 420", f"760 {height}")
    out.append("</g></svg>")
    path.write_text("\n".join(out), encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("runs", type=Path, nargs="+")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    loss_runs, depth_runs, summaries = [], [], []
    data_hashes = set()
    for r in a.runs:
        m = json.loads((r/"manifest.json").read_text())
        s = json.loads((r/"summary.json").read_text())
        c = m["config"]
        data_hashes.add(m["data_sha256"])
        label = f"{r.name} ({c['core_layers']}x{c['loops']}, s{c['seed']})"
        loss_runs.append((label, [(float(x["train_bytes"])/1e6, float(x["val_bpb"]))
                                  for x in read_csv(r/"metrics.csv")]))
        depth_runs.append((label, [(float(x["effective_depth"]), float(x["val_bpb"]))
                                   for x in read_csv(r/"depth.csv")]))
        summaries.append({"run":r.name, "seed":c["seed"], "layers":c["core_layers"],
                          "loops":c["loops"], "parameters":m["parameters"],
                          "training_bytes":s["train_bytes"], "best_step":s["best_step"],
                          "best_val_bpb":s["best_val_ce"]/0.6931471805599453,
                          "training_seconds":s["train_seconds"],
                          "bytes_per_second":s["train_bytes"]/s["train_seconds"],
                          "peak_allocated_mib":s["peak_allocated_mib"],
                          "data_sha256":m["data_sha256"]})
    if len(data_hashes)!=1:
        raise ValueError("Refusing to compare different corpus hashes")
    plot(a.out/"loss.svg", loss_runs, "Training bytes (millions)", "Validation bits / byte")
    plot(a.out/"depth.svg", depth_runs, "Executed core layers", "Validation bits / byte")
    with (a.out/"comparison.csv").open("w", newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summaries[0]))
        w.writeheader(); w.writerows(summaries)
    print("Wrote", a.out/"loss.svg", a.out/"depth.svg", a.out/"comparison.csv")


if __name__ == "__main__":
    main()
