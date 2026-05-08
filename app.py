from flask import Flask, render_template, request
from alignment_core import build_global_matrix, build_local_matrix

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home_page():
    global_matrix = None
    local_matrix = None
    best_local_score = None

    if request.method == "POST":

        seq_alpha = request.form["seq1"].upper()
        seq_beta = request.form["seq2"].upper()

        match_val = int(request.form["match"])
        mismatch_val = int(request.form["mismatch"])
        gap_val = int(request.form["gap"])

        global_matrix = build_global_matrix(seq_alpha, seq_beta, match_val, mismatch_val, gap_val)

        local_matrix, best_local_score = build_local_matrix(
            seq_alpha, seq_beta, match_val, mismatch_val, gap_val
        )

    return render_template(
        "index.html",
        global_matrix=global_matrix,
        local_matrix=local_matrix,
        best_local_score=best_local_score
    )


if __name__ == "__main__":
    app.run(debug=True)