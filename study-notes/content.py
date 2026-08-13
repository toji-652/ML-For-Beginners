# -*- coding: utf-8 -*-
"""Content for the ML-For-Beginners study PDFs.

Each entry in DOCS is one PDF. Blocks use a small DSL understood by
build_notes.render():  h1 h2 h3 p cap bul num code box table terms qa
space pagebreak keep.  Inline markup: **bold**, *italic*, `code`.
"""

# ==========================================================================
# 00 - STUDY PLAN
# ==========================================================================

PLAN = {
    "filename": "00-Study-Plan.pdf",
    "accent": "#2f5d9e",
    "eyebrow": "Machine Learning for Beginners",
    "title": "The 12-Week Study Plan",
    "subtitle": "A paced route through Microsoft's 26-lesson classical ML curriculum, "
                "with checkpoints, time budgets and a survival guide for the parts "
                "that break.",
    "toc": [
        ("1", "How to use this plan"),
        ("2", "Before you start: environment setup"),
        ("3", "The 12-week schedule at a glance"),
        ("4", "Week-by-week detail"),
        ("5", "The study method that actually works"),
        ("6", "Known breakages and version drift"),
        ("7", "What this course does not teach"),
        ("8", "Progress tracker"),
    ],
    "cover_note": [
        "This plan covers the repository checked out at "
        "`~/Projects/switch/ML-For-Beginners` -- Microsoft's **ML-For-Beginners**, "
        "26 lessons across 9 sections, built on Scikit-learn with a Python track "
        "and a parallel R track.",
        "The companion notes PDFs (01-09) go deeper on each section. Read this "
        "plan once, then keep the section notes open while you work.",
    ],
    "blocks": [
        ("h1", "1. How to use this plan"),
        ("p", "This course is 26 lessons. Left unstructured, most people do the first "
              "four, enjoy them, and stop. The schedule below exists to prevent that: "
              "it fixes a pace, names a deliverable for every week, and puts the two "
              "genuinely hard sections (Time Series, Reinforcement Learning) where you "
              "have the momentum to survive them."),
        ("p", "**The pace is 12 weeks at roughly 5-6 hours per week** -- two evening "
              "sessions plus one longer weekend session. That is deliberately "
              "unhurried. Lessons 1-4 are reading; lessons 5-25 are code, and code "
              "takes the time it takes."),
        ("bul", [
              "**Going faster?** Sections 1 and 9 are discussion lessons with no "
              "notebooks. You can compress them into a single sitting each.",
              "**Going slower?** Drop to one session per week and treat this as a "
              "24-week plan. The order still holds.",
              "**Already know Python and pandas?** Skip Week 2 (lesson 5 is a tooling "
              "lesson) and start at the pumpkin data.",
        ]),
        ("box", "key", [
              "Every lesson in this repo has the same shape: a pre-lecture quiz, the "
              "README walkthrough, a `notebook.ipynb` you fill in, a `solution/` "
              "folder, a post-lecture quiz, and an `assignment.md`.",
              "**Do the assignment.** It is the only part that asks you to work "
              "without a guide, which makes it the only part that reliably tells you "
              "whether you learned the lesson.",
        ]),

        ("h1", "2. Before you start: environment setup"),
        ("p", "There is no `requirements.txt` in this repo -- each lesson assumes you "
              "have its libraries. Installing everything up front avoids stopping "
              "mid-lesson to debug pip. Create an isolated environment first:"),
        ("code",
         "python3 -m venv .venv\n"
         "source .venv/bin/activate          # Windows: .venv\\Scripts\\activate\n"
         "\n"
         "# core stack, used from lesson 5 onward\n"
         "pip install jupyter numpy pandas matplotlib seaborn scikit-learn\n"
         "\n"
         "# section-specific\n"
         "pip install imbalanced-learn          # 4-Classification (SMOTE)\n"
         "pip install skl2onnx onnxruntime      # 4-Classification (model export)\n"
         "pip install flask                     # 3-Web-App\n"
         "pip install nltk textblob             # 6-NLP\n"
         "pip install statsmodels               # 7-TimeSeries (ARIMA/SARIMAX)\n"
         "pip install gymnasium pygame          # 8-Reinforcement (see section 6 below)"),
        ("p", "TextBlob and NLTK also need corpora downloaded at runtime, which the "
              "lessons handle with `nltk.download(...)` calls. Run those cells "
              "once and they are cached."),
        ("box", "check", [
              "**Setup is done when** `python -c \"import sklearn, pandas, seaborn; "
              "print(sklearn.__version__)\"` prints a version, and "
              "`jupyter notebook` opens `2-Regression/1-Tools/notebook.ipynb`.",
        ]),

        ("h1", "3. The 12-week schedule at a glance"),
        ("table",
         ["Wk", "Section", "Lessons", "Focus", "Deliverable"],
         [
             ["1", "1-Introduction", "1-4", "What ML is, its history, fairness, and the "
              "end-to-end workflow", "Notes + fairness reflection"],
             ["2", "2-Regression", "5-6", "Scikit-learn tooling; cleaning and "
              "visualising the pumpkin data", "A cleaned DataFrame"],
             ["3", "2-Regression", "7", "Linear and polynomial regression, "
              "categorical features", "A fitted regressor + R-squared"],
             ["4", "2-Regression", "8", "Logistic regression, confusion matrix, "
              "ROC/AUC", "A binary classifier"],
             ["5", "3-Web-App", "9", "Pickle a model, serve it from Flask", "A running "
              "web app"],
             ["6", "4-Classification", "10-11", "Cleaning, balancing with SMOTE, "
              "first multiclass classifiers", "A cuisine classifier"],
             ["7", "4-Classification", "12-13", "SVC, KNN, ensembles; export to ONNX", "A "
              "recommender web app"],
             ["8", "5-Clustering", "14-15", "K-Means, silhouette score, the elbow "
              "method", "A clustered dataset"],
             ["9", "6-NLP", "16-18", "A rule-based bot; NLP tasks; translation and "
              "sentiment", "A working chatbot"],
             ["10", "6-NLP", "19-20", "Hotel reviews: large-scale text processing and "
              "sentiment", "A sentiment pipeline"],
             ["11", "7-TimeSeries", "21-23", "ARIMA and SVR forecasting on energy "
              "data", "Two forecasters compared"],
             ["12", "8 + 9", "24-26", "Q-Learning, Gym, real-world applications, model "
              "debugging", "A trained agent"],
         ],
         [0.62, 1.5, 0.95, 3.15, 1.85]),
        ("p", "Weeks 6-7 and 9-10 are the heaviest. If you need to drop something, drop "
              "lesson 13 (the second web app -- it repeats lesson 9's ideas in "
              "JavaScript) before you drop anything else."),

        ("pagebreak",),
        ("h1", "4. Week-by-week detail"),

        ("h2", "Weeks 1-4  |  Foundations and regression"),
        ("p", "**Week 1** is reading, and it is tempting to skip. Don't skip lesson 3 "
              "(fairness) or lesson 4 (techniques). Lesson 4 is the map of everything "
              "that follows: ask a question, get data, choose features, split, train, "
              "evaluate, tune. Every later lesson is an instance of that loop."),
        ("p", "**Week 2** installs the tooling and then meets the pumpkin dataset "
              "(`2-Regression/data/US-pumpkins.csv`). The data work here is the most "
              "underrated part of the course: you filter to bushel-sold pumpkins, "
              "average the high and low prices, and pull the month out of the date. "
              "Real datasets look like this one, not like the diabetes toy set."),
        ("p", "**Week 3** is your first real model. Correlation first, then simple "
              "linear regression, then polynomial regression through a pipeline, then "
              "one-hot encoded categorical features. **Week 4** switches the target "
              "from a number to a category and introduces the evaluation vocabulary "
              "you will use for the rest of the course -- confusion matrix, precision, "
              "recall, ROC curve."),
        ("box", "check", [
              "**End of Week 4 you should be able to:** explain why R-squared is the "
              "wrong metric for a classifier, read a confusion matrix aloud, and say "
              "what a point on an ROC curve represents.",
        ]),

        ("h2", "Week 5  |  Shipping a model"),
        ("p", "Lesson 9 is the odd one out and the most professionally useful lesson in "
              "the course. You train a model on UFO sighting data, `pickle` it to "
              "disk, and load it inside a Flask route. Nothing about the ML is new; "
              "everything about the deployment is."),
        ("p", "Take the time to understand *why* pickle is used and what its limits "
              "are -- it is Python-version-fragile and unsafe to load from untrusted "
              "sources. Lesson 13 later shows the alternative (ONNX)."),

        ("h2", "Weeks 6-7  |  Classification"),
        ("p", "The cuisine dataset is a wide, sparse, imbalanced ingredient matrix -- "
              "genuinely different from the pumpkin data. Week 6 covers cleaning and "
              "**SMOTE** oversampling, then your first multiclass model. Week 7 is a "
              "tour: LinearSVC, K-Neighbors, SVC, and the ensemble methods."),
        ("p", "Resist the urge to treat the classifier tour as a leaderboard. The "
              "question worth answering is *why* the accuracies differ on this "
              "particular data shape."),

        ("h2", "Week 8  |  Clustering"),
        ("p", "The first unsupervised section. Nigerian song data, K-Means, and two "
              "ways to choose k (silhouette score and the elbow method). This is a "
              "lighter week by design -- use the slack to catch up if Weeks 6-7 ran "
              "over."),

        ("h2", "Weeks 9-10  |  Natural language processing"),
        ("p", "Lesson 16 builds a rule-based bot with no ML in it at all, which is the "
              "point: it shows you what ML is competing against. Lesson 17 is "
              "vocabulary (tokenisation, embeddings, POS tagging, n-grams). Lesson 18 "
              "does translation and sentiment on Jane Austen with TextBlob."),
        ("p", "Lessons 19-20 are the largest data work in the course: a 515,000-row "
              "hotel review dataset that you must **download separately** into "
              "`6-NLP/data/`. Expect the filtering step to take minutes, not seconds. "
              "Budget the whole of Week 10 for it."),
        ("box", "pitfall", [
              "The hotel review CSV is not in the repo -- `6-NLP/data/README.md` is a "
              "one-line placeholder telling you to download it. Do that at the "
              "*start* of Week 10, not when you hit the cell that needs it.",
        ]),

        ("h2", "Week 11  |  Time series"),
        ("p", "The hardest section, because it breaks an assumption every earlier "
              "lesson relied on: that rows are independent and can be shuffled. They "
              "cannot be here. You forecast energy load with ARIMA (statsmodels) and "
              "then with an SVR, and compare."),
        ("p", "If you only half-understand the ARIMA parameters (p, d, q), that is "
              "normal and acceptable at this level. What you must take away is "
              "**walk-forward validation** and why shuffling a time series leaks the "
              "future into the past."),

        ("h2", "Week 12  |  Reinforcement learning and the real world"),
        ("p", "Q-Learning on the Peter-and-the-Wolf grid world, then CartPole in Gym. "
              "The Bellman equation is the whole lesson; everything else is "
              "bookkeeping. Finish with the postscript lessons on real-world "
              "applications and the Responsible AI dashboard, which closes the loop "
              "back to Week 1's fairness lesson."),

        ("pagebreak",),
        ("h1", "5. The study method that actually works"),
        ("p", "Passively reading a notebook teaches almost nothing. Use this loop on "
              "every code lesson:"),
        ("num", [
             "**Read the README first, fully, before opening the notebook.** The "
             "README explains why; the notebook only shows how.",
             "**Predict before you run.** Write down the expected shape, the expected "
             "accuracy ballpark, the expected direction of the coefficient. Then run "
             "the cell. Every surprise is a lesson you actually needed.",
             "**Break one thing.** Remove the scaling step. Shuffle a time series. "
             "Set k to 1. Predict the damage, then measure it. This is where "
             "intuition comes from.",
             "**Rebuild from blank.** Close the solution, open an empty notebook, and "
             "redo the lesson's core model from memory. Whatever you have to look up "
             "is what you did not learn.",
             "**Write three sentences.** What the lesson did, what surprised you, "
             "what you would use it for. Keep these in one running file.",
        ]),
        ("box", "key", [
              "Step 3 is the one people skip and the one that matters most. A model "
              "that works teaches you far less than the same model broken in a way "
              "you predicted correctly.",
        ]),

        ("h1", "6. Known breakages and version drift"),
        ("p", "This curriculum is actively maintained, but library APIs move faster "
              "than course material. Expect these:"),
        ("table",
         ["Where", "Symptom", "Fix"],
         [
             ["8-Reinforcement", "`import gym` fails or `env.step()` returns the wrong "
              "number of values", "Install `gymnasium`, import it as `gym`. `step()` "
              "now returns 5 values (terminated and truncated replace done)."],
             ["Any sklearn lesson", "`FutureWarning` about a renamed or defaulted "
              "parameter", "Usually safe to ignore; read the warning, it names the "
              "replacement."],
             ["4-Classification", "`skl2onnx` version mismatch with your sklearn",
              "Pin a compatible pair, or skip the ONNX export and keep the pickle."],
             ["6-NLP", "`nltk` LookupError for a corpus", "Run the `nltk.download()` "
              "cell; on some systems you also need the `punkt` and `vader_lexicon` "
              "corpora explicitly."],
             ["6-NLP lessons 19-20", "File not found for the hotel reviews CSV",
              "The dataset ships separately -- download it into `6-NLP/data/`."],
         ],
         [1.3, 2.6, 3.1]),
        ("p", "None of these are your mistake. Debugging them is a normal part of "
              "working with an ML codebase, and the course's `TROUBLESHOOTING.md` "
              "covers several more."),

        ("h1", "7. What this course does not teach"),
        ("p", "Know the boundaries so you don't mistake this map for the territory. "
              "This is a **classical ML** course, and deliberately so:"),
        ("bul", [
             "**No deep learning.** No neural networks, no transformers, no "
             "backpropagation. (The repo does ship a standalone "
             "`PyTorch_Fundamentals.ipynb`, but it is not part of the 26 lessons.)",
             "**No implementation from scratch.** You call `LinearRegression()`; you "
             "never write the gradient. If you want the internals, pair this course "
             "with a from-scratch repo afterwards.",
             "**Little production engineering.** One Flask app and one ONNX export. "
             "No monitoring, no retraining, no data versioning, no serving at scale.",
             "**Light statistics.** No hypothesis testing, no confidence intervals, "
             "no causal inference.",
        ]),
        ("p", "What it does teach, better than most: the full workflow from a messy "
              "CSV to a deployed model, applied six times across six genuinely "
              "different data shapes. That repetition is the value."),

        ("h1", "8. Progress tracker"),
        ("table",
         ["Wk", "Lessons", "Notebook done", "Assignment done", "Quiz passed"],
         [
             ["1", "01-04 Introduction", "n/a", "[  ]", "[  ]"],
             ["2", "05-06 Tools, Data", "[  ]", "[  ]", "[  ]"],
             ["3", "07 Linear regression", "[  ]", "[  ]", "[  ]"],
             ["4", "08 Logistic regression", "[  ]", "[  ]", "[  ]"],
             ["5", "09 Web App", "[  ]", "[  ]", "[  ]"],
             ["6", "10-11 Classification 1", "[  ]", "[  ]", "[  ]"],
             ["7", "12-13 Classification 2", "[  ]", "[  ]", "[  ]"],
             ["8", "14-15 Clustering", "[  ]", "[  ]", "[  ]"],
             ["9", "16-18 NLP 1", "[  ]", "[  ]", "[  ]"],
             ["10", "19-20 Hotel reviews", "[  ]", "[  ]", "[  ]"],
             ["11", "21-23 Time series", "[  ]", "[  ]", "[  ]"],
             ["12", "24-26 RL + real world", "[  ]", "[  ]", "[  ]"],
         ],
         [0.5, 2.4, 1.2, 1.3, 1.1]),
        ("box", "key", [
              "**When you finish:** the natural next steps are Microsoft's companion "
              "*Data Science for Beginners* and *AI for Beginners* courses, or a "
              "Kaggle competition on tabular data -- which is exactly the shape of "
              "problem this course prepared you for.",
        ]),
    ],
}


# ==========================================================================
# 01 - INTRODUCTION
# ==========================================================================

S1 = {
    "filename": "01-Notes-Introduction.pdf",
    "accent": "#6a4fb5",
    "eyebrow": "Section 1  |  Lessons 1-4",
    "title": "Introduction to Machine Learning",
    "subtitle": "What ML is, where it came from, how to build it responsibly, and the "
                "workflow that every later lesson follows.",
    "toc": [
        ("1", "What machine learning actually is"),
        ("2", "A short history, and why it matters"),
        ("3", "Fairness and responsible AI"),
        ("4", "The techniques of ML: the workflow"),
        ("5", "Vocabulary you now own"),
        ("6", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `1-Introduction/1-intro-to-ML`, `2-history-of-ML`, `3-fairness`, "
        "`4-techniques-of-ML`.",
        "**No notebooks in this section.** It is all reading and discussion -- which "
        "makes it the easiest section to skim and the most expensive one to have "
        "skimmed.",
    ],
    "blocks": [
        ("h1", "1. What machine learning actually is"),
        ("p", "The traditional way to make a computer do something is to write the "
              "rules yourself. Machine learning inverts that: you supply examples of "
              "inputs paired with correct outputs, and an algorithm *derives* the "
              "rules. The output of training is a **model** -- a function that maps "
              "new inputs to predicted outputs."),
        ("box", "key", [
              "Classical programming: **rules + data -> answers**.",
              "Machine learning: **data + answers -> rules**.",
              "Everything in this course is a variation on the second line.",
        ]),
        ("p", "This matters because some problems have rules that are impossible to "
              "write down. Nobody can enumerate the pixel patterns that constitute a "
              "cat, or the phrasings that constitute a complaint. But we can collect "
              "thousands of labelled examples of each, and let an algorithm find the "
              "structure."),
        ("h2", "Where ML sits inside AI"),
        ("p", "The lesson is careful about a distinction people routinely blur:"),
        ("terms", [
            ("Artificial intelligence", "The broad goal of making machines perform "
             "tasks that appear to require intelligence. Includes approaches with no "
             "learning at all, such as hand-written expert systems."),
            ("Machine learning", "A subset of AI in which behaviour is learned from "
             "data rather than programmed. This course lives entirely here."),
            ("Deep learning", "A subset of ML using many-layered neural networks. "
             "Powerful for images, audio and language; **not covered in this course**."),
            ("Data science", "The wider practice of extracting insight from data, of "
             "which ML is one tool. Much of it is cleaning and visualisation -- which "
             "is why lessons 6, 10 and 14 spend so long there."),
        ]),
        ("h2", "The hype curve, honestly"),
        ("p", "The lesson opens with the hype cycle for a reason. ML is genuinely "
              "transformative for a specific class of problem: one with abundant "
              "relevant data, a clear target, and tolerance for probabilistic answers. "
              "It is a poor fit for problems that are rule-bound, data-poor, or "
              "require guaranteed correctness. Learning to tell these apart is a "
              "large part of becoming useful."),
        ("h2", "The three families you will meet"),
        ("terms", [
            ("Supervised", "Labelled examples; learn input -> output. Regression "
             "(section 2) predicts a number; classification (section 4) predicts a "
             "category."),
            ("Unsupervised", "No labels; find structure. Clustering (section 5) groups "
             "similar records together."),
            ("Reinforcement", "No labelled examples, but a reward signal. An agent "
             "learns a policy by acting and observing consequences (section 8)."),
        ]),

        ("pagebreak",),
        ("h1", "2. A short history, and why it matters"),
        ("p", "The history lesson is not decoration. Two things in it change how you "
              "read the rest of the course."),
        ("h2", "The field has boomed and busted before"),
        ("table",
         ["Period", "What happened", "Why it ended"],
         [
             ["1950", "Turing's *Computing Machinery and Intelligence* asks whether "
              "machines can think; proposes the imitation game.", "-"],
             ["1956", "The Dartmouth Summer Research Project coins 'artificial "
              "intelligence'.", "-"],
             ["1956-1974", "The 'golden years'. Early perceptrons, ELIZA, symbolic "
              "reasoning. Extravagant predictions.", "Compute and data were nowhere "
              "near sufficient; results did not generalise."],
             ["1974-1980", "The first **AI winter**. Funding collapses.", "-"],
             ["1980s", "Expert systems: hand-coded rules from domain specialists. "
              "Commercially real.", "Brittle, expensive to maintain, could not learn."],
             ["1987-1993", "The second chill.", "-"],
             ["1993-2011", "Steady statistical progress; ML separates from symbolic AI.",
              "-"],
             ["Now", "Data, compute and algorithms finally coincide.", "-"],
         ],
         [1.1, 3.6, 2.3]),
        ("p", "The pattern is that each winter followed a period of overclaiming. The "
              "practical lesson for you is to be precise about what a model can do -- "
              "which is exactly what section 9's model-debugging lesson teaches "
              "mechanically."),
        ("h2", "ELIZA is coming back in lesson 16"),
        ("p", "Weizenbaum's ELIZA (1960s) simulated a therapist with pattern matching "
              "and no understanding whatsoever, and people confided in it anyway. In "
              "lesson 16 you build one. Keep the history in mind then: convincing "
              "output is not evidence of comprehension, and that confusion is older "
              "than the field."),

        ("h1", "3. Fairness and responsible AI"),
        ("p", "Models trained on human data inherit human patterns, including the ones "
              "we would not endorse. The lesson frames this with Microsoft's six "
              "responsible AI principles, which are worth knowing as a checklist:"),
        ("terms", [
            ("Fairness", "The model should not allocate opportunities or resources "
             "differently across groups without justification. Watch for allocation "
             "harms, quality-of-service harms, stereotyping, denigration, and "
             "over/under-representation."),
            ("Reliability & safety", "Consistent behaviour under expected conditions "
             "*and* under unanticipated ones."),
            ("Inclusiveness", "Designed for and usable by people across abilities and "
             "backgrounds."),
            ("Security & privacy", "Training data is often personal. Protect it, and "
             "remember models can leak what they memorised."),
            ("Transparency", "Stakeholders should understand how the system works and "
             "what its limits are."),
            ("Accountability", "Someone is answerable for the system's behaviour. "
             "'The model decided' is not an answer."),
        ]),
        ("box", "pitfall", [
              "**Unfairness is usually inherited, not invented.** If historical hiring "
              "data reflects biased hiring, a model trained to reproduce it will "
              "reproduce the bias -- and will do so with a veneer of objectivity that "
              "makes it harder to challenge.",
              "Removing the sensitive attribute does not fix this: correlated proxies "
              "(postcode, school, name) carry the signal anyway.",
        ]),
        ("p", "This lesson connects directly to lesson 26, where the Responsible AI "
              "dashboard gives you concrete tools -- error analysis across cohorts, "
              "feature importance, data distribution checks -- to find these problems "
              "rather than merely worry about them."),

        ("pagebreak",),
        ("h1", "4. The techniques of ML: the workflow"),
        ("p", "This is the most important lesson in the section. Every code lesson "
              "from 5 to 25 is a walk through the same seven steps. Learn them here as "
              "an abstraction and the later lessons become variations rather than "
              "novelties."),
        ("num", [
             "**Ask a question.** What are you predicting, and what decision will the "
             "prediction inform? A question you cannot phrase as 'given X, predict Y' "
             "is not yet an ML problem.",
             "**Collect and prepare data.** In practice the largest step. Missing "
             "values, inconsistent units, duplicated rows, wrong types.",
             "**Choose features and a target.** The *target* is what you predict; "
             "*features* are the inputs you predict it from. Feature selection is a "
             "modelling decision, not a formality.",
             "**Visualise.** Plot before you model. Correlation, distribution and "
             "outliers are visible in seconds and invisible in a summary table.",
             "**Split the data.** Train on one part, evaluate on a part the model has "
             "never seen. Without this you measure memorisation, not learning.",
             "**Train.** Fit the model's parameters to the training set.",
             "**Evaluate and tune.** Score on the held-out data, adjust "
             "hyperparameters, repeat.",
        ]),
        ("box", "key", [
              "**The train/test split is the load-bearing idea of the whole course.** "
              "A model's score on data it was trained on tells you nothing useful, in "
              "the same way that an exam made of questions you already saw tells you "
              "nothing about whether a student understands the subject.",
        ]),
        ("h2", "Parameters vs. hyperparameters"),
        ("p", "A distinction the course uses constantly without always flagging it. "
              "**Parameters** are learned by training -- the coefficients of a "
              "regression, the split points in a tree. **Hyperparameters** are set by "
              "you before training -- the k in K-Means, the C in an SVC, the number of "
              "neighbours in KNN. Training finds parameters; tuning finds "
              "hyperparameters."),
        ("h2", "Overfitting and underfitting"),
        ("terms", [
            ("Underfitting", "The model is too simple to capture the pattern. Poor on "
             "training data *and* test data. Fix: more features, a more flexible model."),
            ("Overfitting", "The model memorised the training data, including its "
             "noise. Excellent on training data, poor on test data. Fix: more data, "
             "fewer features, regularisation, a simpler model."),
        ]),
        ("p", "You will see overfitting concretely in lesson 7, when a high-degree "
              "polynomial curves itself through every training point and predicts "
              "nonsense between them."),

        ("h1", "5. Vocabulary you now own"),
        ("table",
         ["Term", "Meaning in one line"],
         [
             ["Model", "The function learned from data; the artefact training produces."],
             ["Feature", "An input variable. Also called a predictor or independent "
              "variable."],
             ["Target", "The output variable being predicted. Also label, or dependent "
              "variable."],
             ["Training set", "The data the model learns from."],
             ["Test set", "Held-out data used only to estimate real-world performance."],
             ["Parameter", "A value learned during training."],
             ["Hyperparameter", "A value you choose before training."],
             ["Overfitting", "Learning the noise as if it were signal."],
             ["Inference", "Using a trained model to predict on new data."],
         ],
         [1.1, 4.0]),

        ("h1", "6. Self-check"),
        ("qa", [
            ("A colleague says 'we have no labelled data but we want to find natural "
             "customer segments'. Which family of ML is that, and which section of "
             "this course covers it?",
             "Unsupervised learning -- specifically clustering, section 5."),
            ("Why does removing a sensitive attribute like gender from the features "
             "often fail to make a model fair?",
             "Other features act as proxies. Correlated variables carry the same "
             "signal, so the model reconstructs the attribute indirectly."),
            ("You get 99% accuracy on your training set and 62% on your test set. "
             "Name the problem and two fixes.",
             "Overfitting. Fixes: simplify the model, add regularisation, get more "
             "training data, or reduce the number of features."),
            ("What is the difference between a parameter and a hyperparameter?",
             "Parameters are learned by the training process; hyperparameters are set "
             "by you before training begins."),
            ("Why does the course spend three whole lessons (6, 10, 14) on cleaning "
             "and visualising data before modelling?",
             "Because that is the honest proportion of real ML work, and because "
             "model choice is downstream of understanding the data's shape."),
        ]),
    ],
}


# ==========================================================================
# 02 - REGRESSION
# ==========================================================================

S2 = {
    "filename": "02-Notes-Regression.pdf",
    "accent": "#b5562f",
    "eyebrow": "Section 2  |  Lessons 5-8",
    "title": "Regression",
    "subtitle": "Scikit-learn's API, the pumpkin dataset, linear and polynomial "
                "regression, and the jump from predicting numbers to predicting "
                "categories.",
    "toc": [
        ("1", "The Scikit-learn contract"),
        ("2", "Lesson 6: preparing the pumpkin data"),
        ("3", "Lesson 7: linear and polynomial regression"),
        ("4", "Evaluating a regressor"),
        ("5", "Lesson 8: logistic regression"),
        ("6", "Evaluating a classifier"),
        ("7", "Cheat sheet"),
        ("8", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `2-Regression/1-Tools`, `2-Data`, `3-Linear`, `4-Logistic`. "
        "Data: `2-Regression/data/US-pumpkins.csv`.",
        "Each lesson has a `notebook.ipynb` to work in and a `solution/notebook.ipynb` "
        "to check against. There is also a full **R track** under each "
        "`solution/R/` folder.",
    ],
    "blocks": [
        ("h1", "1. The Scikit-learn contract"),
        ("p", "Lesson 5 is a tooling lesson, and its real content is one idea: every "
              "model in Scikit-learn exposes the same tiny interface. Learn it once "
              "and you can drive an algorithm you have never met."),
        ("code",
         "from sklearn.linear_model import LinearRegression\n"
         "\n"
         "model = LinearRegression()      # 1. construct (hyperparameters go here)\n"
         "model.fit(X_train, y_train)     # 2. learn parameters from training data\n"
         "y_pred = model.predict(X_test)  # 3. predict on unseen data\n"
         "model.score(X_test, y_test)     # 4. default metric for this model type"),
        ("box", "key", [
              "**`fit` / `predict` / `score` is the whole API.** In lesson 12 you will "
              "swap `LinearRegression()` for `SVC()` and change nothing else. That "
              "uniformity is Scikit-learn's central design decision, and it is why "
              "the classifier tour in section 4 goes so fast.",
        ]),
        ("p", "Two shape rules cause most beginner errors: `X` must be "
              "two-dimensional (samples x features) and `y` one-dimensional (one "
              "value per sample). A single feature therefore needs reshaping:"),
        ("code",
         "X = df['DayOfYear'].values.reshape(-1, 1)   # (n,) -> (n, 1)\n"
         "y = df['Price'].values                      # stays (n,)"),
        ("p", "Lesson 5 demonstrates this on Scikit-learn's built-in diabetes dataset "
              "before you meet real data -- a deliberately frictionless first model."),

        ("h1", "2. Lesson 6: preparing the pumpkin data"),
        ("p", "`US-pumpkins.csv` is real USDA market data, and it is messy in the ways "
              "real data is messy. This lesson is a masterclass in the unglamorous "
              "80% of ML work."),
        ("h3", "The problems, and what the lesson does about them"),
        ("terms", [
            ("Inconsistent units", "Pumpkins are sold by bushel, by bin, by count. "
             "Prices across different units are not comparable, so the lesson filters "
             "to rows whose `Package` contains 'bushel'."),
            ("A price range, not a price", "Each row has `Low Price` and `High Price`. "
             "The lesson averages them into a single target."),
            ("Fractional bushels", "Some rows are '1 1/9 bushel', others '1/2 "
             "bushel'. Prices must be normalised per bushel before they can be "
             "compared."),
            ("Dates as strings", "The month is the useful signal (pumpkin prices are "
             "seasonal), so the lesson parses `Date` and extracts the month."),
            ("Missing values", "Many columns are largely empty and get dropped rather "
             "than imputed."),
        ]),
        ("code",
         "import pandas as pd\n"
         "\n"
         "pumpkins = pd.read_csv('../data/US-pumpkins.csv')\n"
         "pumpkins = pumpkins[pumpkins['Package'].str.contains('bushel', case=True)]\n"
         "\n"
         "price = (pumpkins['Low Price'] + pumpkins['High Price']) / 2\n"
         "month = pd.DatetimeIndex(pumpkins['Date']).month\n"
         "\n"
         "new_pumpkins = pd.DataFrame({'Month': month, 'Price': price})"),
        ("box", "pitfall", [
              "**The unit normalisation is the step everyone gets wrong.** If you skip "
              "it, a 1/2-bushel price and a 1 1/9-bushel price sit in the same column "
              "as if they were comparable, and every model downstream is quietly "
              "wrong. The model will still train. It will still produce a score. It "
              "will just be meaningless.",
        ]),
        ("h3", "Visualising before modelling"),
        ("p", "The lesson plots price against month with matplotlib. A scatter plot "
              "answers in one second a question a correlation coefficient answers "
              "ambiguously: is there a relationship, is it linear, and are there "
              "outliers distorting it?"),
        ("code",
         "import matplotlib.pyplot as plt\n"
         "\n"
         "plt.scatter(new_pumpkins['Month'], new_pumpkins['Price'])\n"
         "plt.xlabel('Month')\n"
         "plt.ylabel('Price')\n"
         "plt.show()"),

        ("pagebreak",),
        ("h1", "3. Lesson 7: linear and polynomial regression"),
        ("h2", "The idea"),
        ("p", "Linear regression fits the straight line that comes closest to all the "
              "points. 'Closest' has a precise meaning: the line minimising the sum of "
              "squared vertical distances between the points and the line."),
        ("box", "math", [
              "The model is **y = a + b*x** -- intercept `a`, slope `b`.",
              "Training chooses a and b to minimise the **sum of squared residuals**: "
              "the total of (actual - predicted)-squared across all training points.",
              "Squaring does two jobs: it makes errors positive so they cannot cancel, "
              "and it penalises large errors disproportionately -- which is why "
              "outliers pull a regression line so hard.",
        ]),
        ("h2", "Correlation comes first"),
        ("p", "Before fitting, the lesson checks correlation. Pandas gives it in one "
              "call, and the value ranges from -1 (perfect inverse) through 0 (no "
              "linear relationship) to +1 (perfect direct)."),
        ("code",
         "print(new_pumpkins['Month'].corr(new_pumpkins['Price']))"),
        ("p", "A correlation near zero tells you a *straight line* will not help. It "
              "does not tell you there is no relationship -- a U-shaped relationship "
              "has near-zero linear correlation and is perfectly predictable with a "
              "curve. This is precisely the motivation for polynomial regression."),
        ("h2", "Simple linear regression"),
        ("code",
         "from sklearn.linear_model import LinearRegression\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.metrics import mean_squared_error, r2_score\n"
         "\n"
         "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n"
         "\n"
         "lin_reg = LinearRegression()\n"
         "lin_reg.fit(X_train, y_train)\n"
         "pred = lin_reg.predict(X_test)\n"
         "\n"
         "print('slope     ', lin_reg.coef_)\n"
         "print('intercept ', lin_reg.intercept_)\n"
         "print('R2        ', r2_score(y_test, pred))"),
        ("h2", "Polynomial regression"),
        ("p", "Pumpkin prices are seasonal, so a straight line through the months "
              "fits badly. The fix is to add powers of the feature -- month, month "
              "squared, month cubed -- and fit a *linear* model on those derived "
              "features. The model is still linear in its coefficients; only the "
              "features became curved."),
        ("code",
         "from sklearn.preprocessing import PolynomialFeatures\n"
         "from sklearn.pipeline import make_pipeline\n"
         "\n"
         "model = make_pipeline(PolynomialFeatures(degree=2), LinearRegression())\n"
         "model.fit(X_train, y_train)"),
        ("box", "key", [
              "**`make_pipeline` is doing something important.** It chains the "
              "transformation and the model into a single object, so the same "
              "transformation is applied automatically at `predict` time.",
              "Doing this by hand -- transforming the training data, forgetting to "
              "transform the test data identically -- is one of the most common "
              "real-world bugs in ML code.",
        ]),
        ("box", "pitfall", [
              "**Degree is a hyperparameter with teeth.** Raise it far enough and the "
              "curve passes through every training point exactly, scoring perfectly on "
              "training data and catastrophically on test data. Try `degree=2`, then "
              "`degree=10`, and compare train and test scores. That gap is "
              "overfitting, made visible.",
        ]),
        ("h2", "Categorical features"),
        ("p", "Variety and city are categories, not numbers. Encoding them as 1, 2, 3 "
              "would tell the model that variety 3 is somehow three times variety 1. "
              "**One-hot encoding** avoids this by giving each category its own 0/1 "
              "column."),
        ("code",
         "from sklearn.preprocessing import OneHotEncoder\n"
         "from sklearn.compose import ColumnTransformer\n"
         "\n"
         "# pandas equivalent used in the lesson:\n"
         "X = pd.get_dummies(new_pumpkins['Variety'])"),

        ("pagebreak",),
        ("h1", "4. Evaluating a regressor"),
        ("terms", [
            ("R-squared", "The proportion of variance in the target explained by the "
             "model. 1.0 is perfect; 0 means no better than predicting the mean; "
             "negative means worse than the mean. Scale-free, so comparable across "
             "datasets."),
            ("MSE", "Mean squared error -- average of squared residuals. In squared "
             "units, so hard to interpret directly."),
            ("RMSE", "Root of MSE. Back in the target's own units, so 'RMSE of 3.2' "
             "means typical error of about $3.20. Usually the number to report."),
        ]),
        ("box", "check", [
              "**You understand this lesson when** you can explain why a polynomial "
              "model can have a better R-squared than a linear one on training data "
              "while being the worse model.",
        ]),

        ("h1", "5. Lesson 8: logistic regression"),
        ("p", "Same section, different problem. Instead of predicting a pumpkin's "
              "price, you predict its **colour** -- orange or not. The target is now a "
              "category, which makes this classification, despite the name."),
        ("box", "math", [
              "Linear regression outputs any number from minus infinity to plus "
              "infinity. Probabilities must lie in [0, 1].",
              "Logistic regression fixes this by pushing the linear output through the "
              "**sigmoid** function, which squashes any real number into (0, 1). The "
              "result is read as the probability of the positive class, and thresholded "
              "-- usually at 0.5 -- to get a decision.",
              "So: fit a line, then bend it into an S. That is the entire difference.",
        ]),
        ("h2", "Three practical points the lesson makes"),
        ("bul", [
             "**Variables do not need to correlate.** Unlike linear regression, "
             "logistic regression can work well with features that show little "
             "individual correlation with the target.",
             "**It needs a lot of clean data.** Fewer, cleaner rows beat more, messier "
             "ones.",
             "**Binary is not the only option.** Scikit-learn also supports "
             "*multinomial* (three or more unordered classes -- used in section 4) and "
             "*ordinal* (ordered classes) variants.",
        ]),
        ("h2", "Encoding, and why two encoders appear"),
        ("code",
         "from sklearn.preprocessing import LabelEncoder, OrdinalEncoder\n"
         "\n"
         "# features: categories with no meaningful order\n"
         "# target:   the label column, encoded to integers\n"
         "y = LabelEncoder().fit_transform(pumpkins['Color'])"),
        ("p", "`LabelEncoder` is for the **target**; `OrdinalEncoder` and "
              "`OneHotEncoder` are for **features**. Using LabelEncoder on features "
              "silently invents an ordering that does not exist -- a subtle and common "
              "mistake."),
        ("h2", "Seeing the data first"),
        ("p", "The lesson uses seaborn's `catplot` and swarm plots to look at how "
              "colour relates to variety and item size before modelling. With "
              "categorical data, a categorical plot does the job a scatter plot does "
              "for numeric data."),
        ("code",
         "import seaborn as sns\n"
         "\n"
         "sns.catplot(x='Color', y='Item Size', kind='bar', data=pumpkins)"),

        ("h1", "6. Evaluating a classifier"),
        ("p", "Accuracy alone is misleading, and the lesson introduces the tools that "
              "replace it. This vocabulary carries through sections 4, 6 and 9."),
        ("h3", "The confusion matrix"),
        ("p", "A 2x2 table of predicted against actual. The four cells are true "
              "positives, false positives, true negatives, and false negatives. "
              "Every other classification metric is arithmetic on these four numbers."),
        ("code",
         "from sklearn.metrics import confusion_matrix, classification_report\n"
         "\n"
         "print(confusion_matrix(y_test, predictions))\n"
         "print(classification_report(y_test, predictions))"),
        ("terms", [
            ("Precision", "Of everything the model flagged positive, what fraction "
             "really was? Low precision = many false alarms."),
            ("Recall", "Of everything that really was positive, what fraction did the "
             "model catch? Low recall = many misses."),
            ("F1", "The harmonic mean of precision and recall -- one number when you "
             "need a single summary."),
            ("ROC curve", "True positive rate against false positive rate as the "
             "decision threshold sweeps from 0 to 1."),
            ("AUC", "Area under the ROC curve. 1.0 is perfect, 0.5 is random guessing."),
        ]),
        ("box", "key", [
              "**Precision and recall trade off against each other**, and the right "
              "balance is a domain decision, not a technical one.",
              "A cancer screen should favour recall -- a false alarm costs a follow-up "
              "test, a miss costs a life. A spam filter should favour precision -- a "
              "little spam in the inbox is far cheaper than one lost job offer.",
        ]),
        ("box", "pitfall", [
              "**Accuracy lies on imbalanced data.** If 95% of pumpkins are orange, a "
              "model that answers 'orange' every single time scores 95% accuracy while "
              "having learned nothing at all. Its recall on the minority class is zero, "
              "which is what the classification report will show you.",
              "This is exactly the problem SMOTE addresses in lesson 10.",
        ]),

        ("pagebreak",),
        ("h1", "7. Cheat sheet"),
        ("table",
         ["Task", "Code"],
         [
             ["Split data", "`train_test_split(X, y, test_size=0.2, random_state=0)`"],
             ["Fit linear", "`LinearRegression().fit(X_train, y_train)`"],
             ["Polynomial", "`make_pipeline(PolynomialFeatures(2), LinearRegression())`"],
             ["Fit logistic", "`LogisticRegression().fit(X_train, y_train)`"],
             ["Regression score", "`r2_score(y_test, pred)`, `mean_squared_error(...)`"],
             ["Classifier score", "`classification_report(y_test, pred)`"],
             ["Confusion matrix", "`confusion_matrix(y_test, pred)`"],
             ["ROC / AUC", "`roc_curve(...)`, `roc_auc_score(...)`"],
             ["Encode target", "`LabelEncoder().fit_transform(y)`"],
             ["One-hot features", "`pd.get_dummies(df['col'])`"],
             ["Correlation", "`df['a'].corr(df['b'])`"],
         ],
         [1.3, 3.9]),

        ("h1", "8. Self-check"),
        ("qa", [
            ("Why does the pumpkin lesson filter to rows containing 'bushel'?",
             "Prices for different package units are not comparable. Mixing them puts "
             "incommensurable numbers in one target column."),
            ("Your R-squared on training data is 0.98 and on test data is 0.31. What "
             "happened, and what is the most likely cause given lesson 7?",
             "Overfitting -- almost certainly a polynomial degree set too high."),
            ("Why is it wrong to use LabelEncoder on a feature like city name?",
             "It assigns arbitrary integers, implying an order and a magnitude the "
             "categories do not have. Use one-hot encoding instead."),
            ("A fraud classifier has 99.2% accuracy. Why might that be terrible?",
             "If fraud is 0.8% of transactions, predicting 'not fraud' always scores "
             "99.2% and catches nothing. Check recall on the fraud class."),
            ("What does the sigmoid function do in logistic regression?",
             "Squashes the unbounded linear output into (0, 1) so it can be read as a "
             "probability."),
            ("What does `make_pipeline` protect you from?",
             "Applying a transformation to training data and forgetting to apply the "
             "identical transformation at prediction time."),
        ]),
    ],
}


# ==========================================================================
# 03 - WEB APP
# ==========================================================================

S3 = {
    "filename": "03-Notes-Web-App.pdf",
    "accent": "#0f7c86",
    "eyebrow": "Section 3  |  Lesson 9",
    "title": "Building a Web App",
    "subtitle": "Taking a trained model out of the notebook: pickling, Flask, and the "
                "first honest look at what deployment involves.",
    "toc": [
        ("1", "Why this lesson exists"),
        ("2", "The UFO dataset and the model"),
        ("3", "Pickling: saving a trained model"),
        ("4", "The Flask application"),
        ("5", "Deployment considerations"),
        ("6", "Self-check"),
    ],
    "cover_note": [
        "Lesson: `3-Web-App/1-Web-App`. Data: "
        "`3-Web-App/1-Web-App/data/ufos.csv`. A complete worked version lives in "
        "`3-Web-App/1-Web-App/solution/`.",
        "**No new ML in this lesson.** The model is a logistic regression you already "
        "understand. Everything new is software engineering.",
    ],
    "blocks": [
        ("h1", "1. Why this lesson exists"),
        ("p", "A model in a notebook is not useful to anyone but you. This lesson "
              "closes the gap between 'the model works' and 'someone can use it', and "
              "it is the most directly employable hour in the course."),
        ("p", "The shape of the problem: training happens once, offline, and is slow; "
              "prediction happens many times, online, and must be fast. So you split "
              "them. Train in a notebook, **serialise** the fitted model to a file, "
              "and load that file inside a web server that does nothing but predict."),
        ("box", "key", [
              "**Train offline, predict online.** The web app never trains. It loads a "
              "pre-fitted model once at startup and calls `predict()` per request.",
              "This separation is why a model that took twenty minutes to train can "
              "answer a request in a millisecond.",
        ]),

        ("h1", "2. The UFO dataset and the model"),
        ("p", "The data is `ufos.csv` -- reported UFO sightings with a duration, a "
              "date, a country, and latitude/longitude. The task: predict which "
              "**country** a sighting was reported from, given seconds, latitude and "
              "longitude."),
        ("p", "The preparation is deliberately brisk, because you have done this "
              "twice already:"),
        ("code",
         "import pandas as pd\n"
         "from sklearn.preprocessing import LabelEncoder\n"
         "\n"
         "ufos = pd.read_csv('./data/ufos.csv')\n"
         "ufos = pd.DataFrame({'Seconds': ufos['duration (seconds)'],\n"
         "                     'Country': ufos['country'],\n"
         "                     'Latitude': ufos['latitude'],\n"
         "                     'Longitude': ufos['longitude']})\n"
         "\n"
         "ufos.dropna(inplace=True)\n"
         "# keep only plausible sighting durations\n"
         "ufos = ufos[(ufos['Seconds'] >= 1) & (ufos['Seconds'] <= 60)]\n"
         "\n"
         "ufos['Country'] = LabelEncoder().fit_transform(ufos['Country'])"),
        ("p", "Then the familiar three lines. Note that the model is a "
              "`LogisticRegression` doing **multiclass** classification -- several "
              "countries, not two -- which Scikit-learn handles without you asking."),
        ("code",
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.linear_model import LogisticRegression\n"
         "\n"
         "X = ufos[['Seconds', 'Latitude', 'Longitude']]\n"
         "y = ufos['Country']\n"
         "\n"
         "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n"
         "model = LogisticRegression()\n"
         "model.fit(X_train, y_train)"),
        ("box", "pitfall", [
              "**The accuracy here is suspiciously high, and you should notice that.** "
              "Latitude and longitude essentially *are* the country -- the model is "
              "close to looking the answer up rather than predicting it.",
              "This is a mild form of **target leakage**: a feature that encodes the "
              "answer. It makes a fine demo and would be a serious problem in real "
              "work. Ask of every strong feature: would I actually have this value at "
              "prediction time, and does it secretly contain the target?",
        ]),

        ("h1", "3. Pickling: saving a trained model"),
        ("p", "`pickle` is Python's object serialisation format. A fitted Scikit-learn "
              "model is just a Python object holding learned arrays, so pickling it "
              "writes the trained state to disk."),
        ("code",
         "import pickle\n"
         "\n"
         "# after fitting, in the notebook\n"
         "pickle.dump(model, open('ufo-model.pkl', 'wb'))\n"
         "\n"
         "# later, in the web app\n"
         "model = pickle.load(open('ufo-model.pkl', 'rb'))\n"
         "print(model.predict([[50, 44, -12]]))"),
        ("box", "pitfall", [
              "**Never unpickle a file you did not create.** Unpickling can execute "
              "arbitrary code by design, so a malicious `.pkl` is a remote code "
              "execution vector.",
              "**Pickle is also fragile across versions.** A model pickled with one "
              "Scikit-learn version may refuse to load, or -- worse -- load with "
              "subtly different behaviour under another. Record the versions you used.",
              "Lesson 13 introduces **ONNX** as the portable alternative that solves "
              "both problems.",
        ]),

        ("pagebreak",),
        ("h1", "4. The Flask application"),
        ("p", "Flask is a minimal Python web framework. The app has three files that "
              "matter, and the structure is worth memorising because almost every "
              "small ML service looks like this:"),
        ("table",
         ["File", "Role"],
         [
             ["`app.py`", "The server: loads the pickled model, defines the routes, "
              "runs the app."],
             ["`templates/index.html`", "The page: an HTML form that collects the "
              "three feature values and displays the prediction."],
             ["`static/css/styles.css`", "Styling. Not load-bearing."],
             ["`ufo-model.pkl`", "The trained model, produced by the notebook."],
             ["`requirements.txt`", "Dependencies, so the app is reproducible elsewhere."],
         ],
         [1.5, 3.7]),
        ("h3", "The server, in essence"),
        ("code",
         "import numpy as np\n"
         "import pickle\n"
         "from flask import Flask, request, render_template\n"
         "\n"
         "app = Flask(__name__)\n"
         "model = pickle.load(open('./ufo-model.pkl', 'rb'))   # loaded ONCE\n"
         "\n"
         "@app.route('/')\n"
         "def home():\n"
         "    return render_template('index.html')\n"
         "\n"
         "@app.route('/predict', methods=['POST'])\n"
         "def predict():\n"
         "    int_features = [int(x) for x in request.form.values()]\n"
         "    final_features = [np.array(int_features)]\n"
         "    prediction = model.predict(final_features)\n"
         "    output = prediction[0]\n"
         "    return render_template('index.html',\n"
         "                           prediction_text='Likely country: {}'.format(output))\n"
         "\n"
         "if __name__ == '__main__':\n"
         "    app.run(debug=True)"),
        ("box", "key", [
              "**The model is loaded at import time, outside the route function.** If "
              "you load it inside `predict()`, you re-read the file on every single "
              "request and your service becomes needlessly slow.",
              "This is the single most common performance mistake in beginner ML "
              "services.",
        ]),
        ("h3", "The prediction is an integer, not a country"),
        ("p", "Remember that `LabelEncoder` turned country names into integers. The "
              "model predicts an integer, so the app must map it back to a name to "
              "show the user. Whatever you used to encode the target must travel with "
              "the model -- either pickled alongside it, or reconstructed identically."),
        ("code",
         "python app.py\n"
         "# then open http://127.0.0.1:5000 in a browser"),

        ("h1", "5. Deployment considerations"),
        ("p", "The lesson raises the question of when a web app is the right choice at "
              "all. Worth thinking through properly:"),
        ("bul", [
             "**Web app** -- the model is large, needs to stay private, or must be "
             "updated centrally without shipping anything to users.",
             "**In-browser (ONNX / TensorFlow.js)** -- data is sensitive and should "
             "not leave the device, or you need offline operation, or you want zero "
             "server cost. This is what lesson 13 builds.",
             "**Mobile / embedded** -- latency matters and connectivity is unreliable.",
        ]),
        ("box", "pitfall", [
              "**`debug=True` is for development only.** It exposes an interactive "
              "debugger that allows arbitrary code execution. Never run it on a "
              "server that is reachable from the internet.",
        ]),
        ("p", "Things this app deliberately does not do, and which real services must: "
              "validate and sanitise input, handle malformed requests without "
              "crashing, log predictions for later analysis, monitor for drift in the "
              "input distribution, and version the model so a bad deployment can be "
              "rolled back."),

        ("h1", "6. Self-check"),
        ("qa", [
            ("Why is the model loaded outside the route function rather than inside?",
             "So the file is read once at startup rather than on every request."),
            ("Give two reasons pickle is a poor choice for distributing a model to "
             "other people.",
             "Unpickling untrusted files executes arbitrary code; and pickles are "
             "fragile across library and Python versions."),
            ("The UFO model scores very well. Why is that not as impressive as it "
             "looks?",
             "Latitude and longitude nearly determine the country, so the features "
             "effectively contain the answer -- a form of target leakage."),
            ("Your app predicts `4` instead of a country name. What went wrong?",
             "Nothing -- the target was label-encoded. You need the inverse mapping to "
             "turn the integer back into a country name."),
            ("When would you run the model in the user's browser instead of on a "
             "server?",
             "When the input data is sensitive and should not leave the device, when "
             "you need offline capability, or when you want to avoid server costs."),
        ]),
    ],
}


# ==========================================================================
# 04 - CLASSIFICATION
# ==========================================================================

S4 = {
    "filename": "04-Notes-Classification.pdf",
    "accent": "#a03562",
    "eyebrow": "Section 4  |  Lessons 10-13",
    "title": "Classification",
    "subtitle": "Imbalanced data and SMOTE, a tour of five classifiers, and shipping a "
                "model to the browser with ONNX.",
    "toc": [
        ("1", "The cuisine problem"),
        ("2", "Lesson 10: cleaning and balancing"),
        ("3", "Choosing a classifier"),
        ("4", "Lesson 11: logistic regression, multiclass"),
        ("5", "Lesson 12: the classifier tour"),
        ("6", "Lesson 13: ONNX and the browser"),
        ("7", "Cheat sheet"),
        ("8", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `4-Classification/1-Introduction`, `2-Classifiers-1`, "
        "`3-Classifiers-2`, `4-Applied`. Data: `4-Classification/data/cuisines.csv` "
        "and `cleaned_cuisines.csv`.",
        "This is the densest section in the course. Budget two weeks.",
    ],
    "blocks": [
        ("h1", "1. The cuisine problem"),
        ("p", "Given a list of ingredients, predict the cuisine: Indian, Thai, "
              "Japanese, Chinese or Korean. The data shape is completely different "
              "from the pumpkin data and that is the point of the section."),
        ("terms", [
            ("Wide", "Hundreds of ingredient columns, one per possible ingredient."),
            ("Sparse", "Any single dish uses a handful of ingredients, so almost every "
             "cell is 0."),
            ("Binary features", "Each column is simply 'does this dish contain this "
             "ingredient', 1 or 0."),
            ("Imbalanced", "The five cuisines are not equally represented, which "
             "distorts training."),
            ("Multiclass", "Five outcomes, not two -- and they have no order."),
        ]),
        ("box", "key", [
              "This is the classic **bag-of-features** shape: many binary columns, "
              "mostly zero. Text data has the same shape, which is why the classifiers "
              "you learn here reappear in section 6's NLP work.",
        ]),

        ("h1", "2. Lesson 10: cleaning and balancing"),
        ("h2", "Exploring"),
        ("p", "The lesson counts recipes per cuisine, then finds the most common "
              "ingredients per cuisine, then drops the ingredients that are so common "
              "they carry no signal (rice, garlic, ginger appear everywhere)."),
        ("code",
         "import pandas as pd\n"
         "\n"
         "df = pd.read_csv('../data/cuisines.csv')\n"
         "df.cuisine.value_counts().plot.barh()\n"
         "\n"
         "# features are every column except the label and bookkeeping columns\n"
         "labels_df = df['cuisine']\n"
         "features_df = df.drop(['cuisine', 'Unnamed: 0'], axis=1)"),
        ("box", "key", [
              "**A feature that appears in every class is useless for separating "
              "classes.** Rice in an Asian-cuisine dataset carries almost no "
              "information. Removing such columns reduces noise and speeds training.",
              "The mirror-image idea drives TF-IDF in NLP: weight a term by how "
              "*unusual* it is, not just how frequent.",
        ]),
        ("h2", "Balancing with SMOTE"),
        ("p", "If Korean recipes are a fifth as common as Indian ones, the model can "
              "score well while essentially ignoring Korean. **SMOTE** (Synthetic "
              "Minority Over-sampling Technique) fixes this by generating new "
              "synthetic minority examples."),
        ("box", "math", [
              "SMOTE does not copy existing rows. For a minority sample, it finds a "
              "near neighbour of the same class and creates a new point somewhere on "
              "the line between them.",
              "The result is plausible new examples rather than duplicates, which "
              "gives the model something genuinely new to learn from instead of just "
              "reweighting what it has already seen.",
        ]),
        ("code",
         "from imblearn.over_sampling import SMOTE\n"
         "\n"
         "oversample = SMOTE()\n"
         "transformed_features, transformed_labels = oversample.fit_resample(\n"
         "    features_df, labels_df)\n"
         "\n"
         "print(transformed_labels.value_counts())   # now roughly equal"),
        ("box", "pitfall", [
              "**Balance the training set only, never the test set.** The test set "
              "must reflect reality; if you oversample it, your score describes a "
              "world that does not exist.",
              "The stricter version of this rule: apply SMOTE *after* the train/test "
              "split, not before. Applied before, synthetic points derived from "
              "training rows can leak into the test set.",
        ]),
        ("p", "The cleaned, balanced result is saved to `cleaned_cuisines.csv`, which "
              "lessons 11-13 all load. If you skip lesson 10, the file is already in "
              "the repo -- but do the lesson anyway, because the balancing decision is "
              "the interesting part."),

        ("pagebreak",),
        ("h1", "3. Choosing a classifier"),
        ("p", "Lesson 11 makes a point worth internalising: there is no way to know in "
              "advance which classifier wins. The professional approach is to try "
              "several and compare, guided by the shape of your data."),
        ("table",
         ["Classifier", "How it decides", "Good when"],
         [
             ["Logistic regression", "Fits a linear boundary, outputs calibrated "
              "probabilities", "Features are roughly linearly separable; you want "
              "interpretable coefficients"],
             ["Linear SVC", "Finds the maximum-margin linear boundary", "High "
              "dimensional, sparse data -- exactly this dataset"],
             ["K-Neighbors", "Votes among the k closest training points", "Boundaries "
              "are irregular; data is low-dimensional and not too large"],
             ["SVC (RBF kernel)", "Maximum-margin boundary in an implicitly "
              "transformed space", "Non-linear boundaries; medium-sized data"],
             ["Random Forest", "Averages many decision trees on random subsets",
              "Mixed feature types, non-linear interactions, minimal tuning"],
             ["AdaBoost", "Chains weak learners, each fixing the last one's mistakes",
              "Similar to above; often strong out of the box"],
         ],
         [1.3, 2.4, 2.3]),
        ("box", "key", [
              "**Linear models often win on wide, sparse data.** With hundreds of "
              "binary columns, classes are frequently separable by a hyperplane "
              "already, and the extra flexibility of a non-linear model buys "
              "overfitting rather than accuracy.",
        ]),

        ("h1", "4. Lesson 11: logistic regression, multiclass"),
        ("p", "You met logistic regression in lesson 8 with two classes. With five, "
              "Scikit-learn offers two strategies:"),
        ("terms", [
            ("One-vs-rest (ovr)", "Train five binary classifiers -- 'Indian or not', "
             "'Thai or not', and so on. Predict with whichever is most confident."),
            ("Multinomial", "Train a single model that outputs a probability "
             "distribution over all five classes at once, using softmax."),
        ]),
        ("code",
         "from sklearn.linear_model import LogisticRegression\n"
         "from sklearn.model_selection import train_test_split\n"
         "from sklearn.metrics import classification_report\n"
         "\n"
         "X_train, X_test, y_train, y_test = train_test_split(\n"
         "    transformed_features, transformed_labels, test_size=0.3)\n"
         "\n"
         "lr = LogisticRegression(multi_class='ovr', solver='liblinear')\n"
         "lr.fit(X_train, np.ravel(y_train))\n"
         "\n"
         "print(classification_report(y_test, lr.predict(X_test)))"),
        ("p", "The lesson then does something genuinely useful: it inspects a single "
              "prediction's probability across all five cuisines, so you can see the "
              "model's uncertainty rather than just its answer."),
        ("code",
         "test = X_test.iloc[50].values.reshape(-1, 1).T\n"
         "proba = lr.predict_proba(test)\n"
         "classes = lr.classes_\n"
         "\n"
         "resultdf = pd.DataFrame(data=proba, columns=classes)\n"
         "print(resultdf.T.sort_values(by=[0], ascending=False).head())"),
        ("box", "key", [
              "**`predict_proba` is more informative than `predict`.** A prediction of "
              "'Thai' at 0.94 and a prediction of 'Thai' at 0.31 are very different "
              "claims, and only the probabilities distinguish them.",
              "In a real product this is what lets you say 'I'm not sure' instead of "
              "guessing confidently.",
        ]),

        ("pagebreak",),
        ("h1", "5. Lesson 12: the classifier tour"),
        ("p", "The lesson's efficiency comes from the uniform API: define a dictionary "
              "of classifiers, loop, and compare. Nothing but the constructor changes."),
        ("code",
         "from sklearn.svm import SVC\n"
         "from sklearn.neighbors import KNeighborsClassifier\n"
         "from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier\n"
         "from sklearn.linear_model import LogisticRegression\n"
         "from sklearn.metrics import accuracy_score, classification_report\n"
         "\n"
         "C = 10\n"
         "classifiers = {\n"
         "    'Linear SVC':     SVC(kernel='linear', C=C, probability=True),\n"
         "    'KNN':            KNeighborsClassifier(C),\n"
         "    'SVC':            SVC(),\n"
         "    'RFST':           RandomForestClassifier(n_estimators=100),\n"
         "    'ADA':            AdaBoostClassifier(n_estimators=100),\n"
         "}\n"
         "\n"
         "for name, classifier in classifiers.items():\n"
         "    classifier.fit(X_train, np.ravel(y_train))\n"
         "    y_pred = classifier.predict(X_test)\n"
         "    print(name, round(accuracy_score(y_test, y_pred) * 100, 2))"),
        ("h2", "What each one is actually doing"),
        ("h3", "Support Vector Classifier"),
        ("p", "An SVC finds the boundary with the widest possible margin between "
              "classes. Only the points nearest the boundary -- the **support "
              "vectors** -- determine where it sits; you could delete every other "
              "training point and get the same model."),
        ("p", "The **kernel** controls the boundary's shape. `kernel='linear'` gives a "
              "straight boundary; the default `'rbf'` allows curved boundaries by "
              "implicitly mapping the data into a higher-dimensional space where a "
              "straight cut works."),
        ("terms", [
            ("C", "Regularisation strength, inverted. Small C = wide margin, more "
             "training errors tolerated, simpler model. Large C = narrow margin, fewer "
             "training errors, more overfitting risk."),
        ]),
        ("h3", "K-Neighbors"),
        ("p", "No training in any meaningful sense -- it memorises the training set. "
              "To predict, it finds the k nearest training points and takes a majority "
              "vote. Small k gives a jagged, noise-sensitive boundary; large k "
              "smooths it, eventually to the point of predicting the majority class "
              "everywhere."),
        ("box", "pitfall", [
              "**KNN depends entirely on distance, so feature scale dominates it.** A "
              "feature measured in thousands drowns out a feature measured in "
              "fractions, regardless of which is more informative. Scale before you "
              "use KNN.",
              "It also degrades in high dimensions -- with hundreds of sparse columns, "
              "all points become roughly equidistant. That is why KNN tends to "
              "underperform on this dataset.",
        ]),
        ("h3", "Random Forest and AdaBoost"),
        ("p", "Both are **ensembles**: many weak models combined into a strong one. "
              "They differ in how."),
        ("terms", [
            ("Random Forest (bagging)", "Trains many deep trees **in parallel**, each "
             "on a random subset of rows and features, then averages their votes. "
             "Individual trees overfit; averaging cancels out their uncorrelated "
             "errors. Reduces variance."),
            ("AdaBoost (boosting)", "Trains simple trees **in sequence**, each one "
             "weighted to focus on the examples the previous ones got wrong. Reduces "
             "bias."),
        ]),

        ("h1", "6. Lesson 13: ONNX and the browser"),
        ("p", "The final lesson retrains the best classifier and exports it to **ONNX** "
              "(Open Neural Network Exchange), a portable model format that is not "
              "tied to Python or Scikit-learn. The web app then runs the model "
              "entirely in the browser with `onnxruntime-web`."),
        ("code",
         "from skl2onnx import convert_sklearn\n"
         "from skl2onnx.common.data_types import FloatTensorType\n"
         "\n"
         "initial_type = [('float_input', FloatTensorType([None, 380]))]\n"
         "onx = convert_sklearn(model, initial_types=initial_type)\n"
         "\n"
         "with open('./model.onnx', 'wb') as f:\n"
         "    f.write(onx.SerializeToString())"),
        ("box", "key", [
              "**ONNX solves both of pickle's problems.** It is a language-neutral "
              "format, so the model runs in JavaScript, C#, or Java; and it describes "
              "the computation as data rather than as executable Python, so loading "
              "one is not a code-execution risk.",
              "The cost: only the model's maths is exported. Your preprocessing does "
              "not come with it and must be reimplemented on the other side -- which "
              "is exactly what the JavaScript in this lesson is doing when it builds "
              "the 380-element ingredient vector by hand.",
        ]),
        ("box", "pitfall", [
              "**The input tensor shape must match the training features exactly** -- "
              "here, 380 ingredient columns in the same order. A mismatch produces "
              "either an error or, worse, confident nonsense.",
        ]),
        ("p", "Contrast with lesson 9: there, the model lived on the server and data "
              "travelled to it. Here, the model travels to the user and the data never "
              "leaves the browser. That is a meaningful privacy and cost difference, "
              "not just a technical one."),

        ("pagebreak",),
        ("h1", "7. Cheat sheet"),
        ("table",
         ["Task", "Code"],
         [
             ["Balance classes", "`SMOTE().fit_resample(X, y)`"],
             ["Multiclass logistic", "`LogisticRegression(multi_class='ovr', "
              "solver='liblinear')`"],
             ["Probabilities", "`model.predict_proba(X)` with `model.classes_`"],
             ["Linear SVC", "`SVC(kernel='linear', C=10, probability=True)`"],
             ["KNN", "`KNeighborsClassifier(n_neighbors=10)`"],
             ["Random Forest", "`RandomForestClassifier(n_estimators=100)`"],
             ["AdaBoost", "`AdaBoostClassifier(n_estimators=100)`"],
             ["Compare models", "loop a dict of classifiers, print `accuracy_score`"],
             ["Export ONNX", "`convert_sklearn(model, initial_types=...)`"],
         ],
         [1.3, 3.9]),

        ("h1", "8. Self-check"),
        ("qa", [
            ("Why does SMOTE create synthetic points rather than duplicating minority "
             "rows?",
             "Duplicates add no new information and encourage memorisation. Synthetic "
             "points interpolated between real neighbours give the model genuinely "
             "new, plausible examples."),
            ("Why must you never apply SMOTE to the test set?",
             "The test set must reflect the real class distribution. Balancing it "
             "produces a score for a world that does not exist."),
            ("Why does KNN tend to do poorly on the cuisine data?",
             "It relies on distance, and in a wide, sparse, high-dimensional space all "
             "points become roughly equidistant, so 'nearest' stops being meaningful."),
            ("What is the difference between bagging and boosting?",
             "Bagging trains many models in parallel on random subsets and averages "
             "them, reducing variance. Boosting trains models sequentially, each "
             "focusing on the previous one's errors, reducing bias."),
            ("Name two advantages ONNX has over pickle.",
             "It is language-neutral so it runs outside Python, and it is not "
             "executable code so loading it is not a security risk."),
            ("Your ONNX model in the browser returns confident but wrong answers. What "
             "is the first thing to check?",
             "That the input vector is built in exactly the same order and length as "
             "the training features."),
        ]),
    ],
}


# ==========================================================================
# 05 - CLUSTERING
# ==========================================================================

S5 = {
    "filename": "05-Notes-Clustering.pdf",
    "accent": "#4a7c2f",
    "eyebrow": "Section 5  |  Lessons 14-15",
    "title": "Clustering",
    "subtitle": "The first unsupervised section: finding structure in Nigerian music "
                "data with K-Means, and the two standard ways to choose k.",
    "toc": [
        ("1", "What changes without labels"),
        ("2", "Lesson 14: visualising the data"),
        ("3", "How K-Means works"),
        ("4", "Choosing k: elbow and silhouette"),
        ("5", "Lesson 15: building the model"),
        ("6", "When K-Means fails"),
        ("7", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `5-Clustering/1-Visualize`, `2-K-Means`. Data: "
        "`5-Clustering/data/nigerian-songs.csv` -- Spotify audio features "
        "(danceability, acousticness, tempo, popularity) for Nigerian tracks.",
        "A lighter section than 4 or 6. Use the spare time to catch up.",
    ],
    "blocks": [
        ("h1", "1. What changes without labels"),
        ("p", "Every model so far learned from examples with known answers. Clustering "
              "has no answers. You hand the algorithm unlabelled records and it "
              "partitions them into groups by similarity. Nobody tells it what the "
              "groups mean -- that interpretation is your job afterwards."),
        ("box", "key", [
              "**There is no accuracy score in unsupervised learning**, because there "
              "is nothing to be accurate against. Evaluation asks a different "
              "question: are the clusters *internally tight and mutually "
              "well-separated*? That is what the silhouette score measures.",
        ]),
        ("p", "The lesson lists the main families. K-Means is the one you implement, "
              "but knowing the alternatives tells you when it is the wrong tool:"),
        ("terms", [
            ("Centroid-based", "Groups form around centre points. K-Means. Fast, "
             "requires you to pick k in advance."),
            ("Density-based", "Groups are dense regions separated by sparse ones. "
             "DBSCAN. Finds arbitrary shapes, handles noise, no k needed."),
            ("Hierarchical", "Builds a tree of nested clusters, cut at whatever level "
             "you choose. No k needed up front."),
            ("Distribution-based", "Assumes the data is a mixture of probability "
             "distributions and fits them. Gives soft (probabilistic) membership."),
        ]),

        ("h1", "2. Lesson 14: visualising the data"),
        ("p", "The dataset is Spotify audio features for Nigerian songs -- "
              "`danceability`, `acousticness`, `energy`, `tempo`, `popularity`, plus "
              "the artist's top genre. Lesson 14 is entirely exploration, and it earns "
              "its place: clustering blind is how you end up with meaningless groups."),
        ("code",
         "import pandas as pd\n"
         "import seaborn as sns\n"
         "\n"
         "df = pd.read_csv('../data/nigerian-songs.csv')\n"
         "df.info()\n"
         "df.describe()\n"
         "\n"
         "top = df['artist_top_genre'].value_counts()\n"
         "sns.barplot(x=top[:5].index, y=top[:5].values)"),
        ("p", "The lesson narrows to the three most common genres, drops songs with "
              "zero popularity, and inspects how the numeric features distribute "
              "within each genre. If two genres overlap completely on every feature, "
              "no clustering algorithm will separate them -- and you want to know that "
              "*before* you spend an hour tuning k."),
        ("box", "key", [
              "**Clustering finds structure in the features you give it, not the "
              "structure you had in mind.** If you cluster on tempo and energy, you "
              "get groups that differ in tempo and energy. Whether those correspond to "
              "genre is an empirical question, and often the answer is no.",
        ]),
        ("h3", "Scaling is not optional"),
        ("p", "K-Means measures Euclidean distance. `tempo` runs to ~200 while "
              "`danceability` sits in [0, 1], so without scaling tempo alone decides "
              "every cluster."),
        ("code",
         "from sklearn.preprocessing import StandardScaler\n"
         "\n"
         "X = StandardScaler().fit_transform(df[['danceability', 'energy', 'tempo']])"),

        ("pagebreak",),
        ("h1", "3. How K-Means works"),
        ("p", "The algorithm is four steps, and it is worth knowing because its "
              "failure modes follow directly from them."),
        ("num", [
             "**Choose k** and place k centroids at random positions.",
             "**Assign** every point to its nearest centroid. That forms k clusters.",
             "**Move** each centroid to the mean position of the points assigned to it.",
             "**Repeat** steps 2 and 3 until the assignments stop changing.",
        ]),
        ("box", "math", [
              "K-Means minimises **inertia**: the total squared distance from each "
              "point to the centroid of its cluster.",
              "Two consequences fall out of that objective. Inertia always decreases "
              "as k increases (at k = n every point is its own cluster and inertia is "
              "zero), so you cannot pick k by minimising it. And because it uses "
              "squared Euclidean distance, K-Means implicitly prefers **round, "
              "similarly-sized clusters** -- which is exactly when it fails.",
        ]),
        ("box", "pitfall", [
              "**The random initialisation means K-Means is not deterministic.** Two "
              "runs can produce different clusterings. Scikit-learn mitigates this by "
              "running the algorithm `n_init` times and keeping the best, and by "
              "using the smarter `k-means++` initialisation by default.",
              "Set `random_state` when you need reproducible results.",
        ]),

        ("h1", "4. Choosing k: elbow and silhouette"),
        ("p", "The central difficulty of K-Means is that you must supply k before you "
              "know anything about the structure. Two standard heuristics:"),
        ("h3", "The elbow method"),
        ("p", "Plot inertia against k. It always falls, but usually there is a k where "
              "it stops falling *steeply* -- the bend. Beyond that point extra "
              "clusters buy little. Choose the elbow."),
        ("code",
         "from sklearn.cluster import KMeans\n"
         "import matplotlib.pyplot as plt\n"
         "\n"
         "wcss = []\n"
         "for i in range(1, 11):\n"
         "    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)\n"
         "    kmeans.fit(X)\n"
         "    wcss.append(kmeans.inertia_)\n"
         "\n"
         "plt.plot(range(1, 11), wcss)\n"
         "plt.xlabel('Number of clusters')\n"
         "plt.ylabel('WCSS')\n"
         "plt.show()"),
        ("h3", "The silhouette score"),
        ("p", "A more principled measure. For each point it compares how close that "
              "point is to its own cluster versus the nearest other cluster, and "
              "averages across all points."),
        ("terms", [
            ("Near +1", "Well clustered -- points sit far from neighbouring clusters."),
            ("Near 0", "Points lie on the boundary between clusters; the structure is "
             "ambiguous."),
            ("Near -1", "Points are probably in the wrong cluster."),
        ]),
        ("code",
         "from sklearn.metrics import silhouette_score\n"
         "\n"
         "labels = KMeans(n_clusters=3, random_state=42).fit_predict(X)\n"
         "print(silhouette_score(X, labels))"),
        ("box", "key", [
              "Unlike inertia, the silhouette score **does not automatically improve "
              "with more clusters**, so you can legitimately pick the k that maximises "
              "it. Use the elbow for a quick look, silhouette for the decision.",
        ]),

        ("h1", "5. Lesson 15: building the model"),
        ("code",
         "from sklearn.cluster import KMeans\n"
         "\n"
         "kmeans = KMeans(n_clusters=3, random_state=0)\n"
         "kmeans.fit(X)\n"
         "\n"
         "y_pred = kmeans.predict(X)\n"
         "print(kmeans.cluster_centers_)     # where the centroids ended up\n"
         "print(kmeans.inertia_)             # total within-cluster distance"),
        ("p", "The lesson then compares the discovered clusters against the actual "
              "genre labels -- which it could only do because this dataset happens to "
              "have labels. The agreement is mediocre, and the lesson is honest about "
              "it. That honesty is the most valuable thing in the section."),
        ("box", "key", [
              "**Poor cluster/label agreement is a real result, not a failure to "
              "debug.** It tells you that these audio features do not carve the data "
              "along genre lines. Genre is a cultural category; danceability and tempo "
              "are acoustic measurements. There is no reason they must coincide.",
        ]),

        ("h1", "6. When K-Means fails"),
        ("table",
         ["Situation", "Why it breaks", "What to use instead"],
         [
             ["Elongated or crescent clusters", "K-Means assigns by distance to a "
              "centre, so it carves out round regions", "DBSCAN, spectral clustering"],
             ["Clusters of very different sizes", "The large cluster's centroid pulls "
              "in the small cluster's points", "Gaussian mixture models"],
             ["Unscaled features", "The largest-range feature dominates the distance",
              "Scale first -- always"],
             ["Many outliers", "Outliers drag centroids away from the real centre",
              "DBSCAN, which labels them as noise"],
             ["Very high dimensions", "Distances converge and stop discriminating",
              "Reduce dimensions first (e.g. PCA)"],
         ],
         [1.7, 2.4, 1.9]),

        ("h1", "7. Self-check"),
        ("qa", [
            ("Why can you not choose k by picking the value with the lowest inertia?",
             "Inertia always decreases as k grows, reaching zero when every point is "
             "its own cluster. It has no minimum to find."),
            ("What does a silhouette score near 0 tell you?",
             "Points sit roughly on the boundary between clusters -- the clustering is "
             "ambiguous and the structure may not really be there."),
            ("Why must features be scaled before K-Means?",
             "It uses Euclidean distance, so a large-range feature like tempo would "
             "dominate a [0,1] feature like danceability regardless of relevance."),
            ("Two runs of K-Means on the same data give different clusters. Is "
             "something broken?",
             "No. Initial centroids are random. Use `random_state` for "
             "reproducibility; `n_init` already runs it repeatedly and keeps the best."),
            ("The clusters do not match the genre labels. What have you learned?",
             "That the chosen audio features do not separate the data along genre "
             "lines. That is a finding about the features, not a bug."),
        ]),
    ],
}


# ==========================================================================
# 06 - NLP
# ==========================================================================

S6 = {
    "filename": "06-Notes-NLP.pdf",
    "accent": "#8a5a1f",
    "eyebrow": "Section 6  |  Lessons 16-20",
    "title": "Natural Language Processing",
    "subtitle": "From a rule-based bot with no ML in it at all, to sentiment analysis "
                "over half a million hotel reviews.",
    "toc": [
        ("1", "Lesson 16: a bot with no machine learning"),
        ("2", "Lesson 17: the standard NLP tasks"),
        ("3", "Lesson 18: translation and sentiment"),
        ("4", "Lessons 19-20: the hotel reviews"),
        ("5", "Working with data at this size"),
        ("6", "Cheat sheet"),
        ("7", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `6-NLP/1-Introduction-to-NLP` through `5-Hotel-Reviews-2`.",
        "**The hotel review dataset is not in this repo.** `6-NLP/data/README.md` is a "
        "placeholder telling you to download it. Do that before you start lesson 19 -- "
        "it is a large file and the lessons are unusable without it.",
    ],
    "blocks": [
        ("h1", "1. Lesson 16: a bot with no machine learning"),
        ("p", "The section opens by building a conversational bot that contains no "
              "learning whatsoever -- it matches patterns and emits canned responses. "
              "This is deliberate and it is the most interesting pedagogical choice in "
              "the course."),
        ("p", "The ancestor is **ELIZA** (Weizenbaum, 1960s), which simulated a "
              "Rogerian therapist by reflecting the user's own words back as "
              "questions. People formed emotional attachments to it. It understood "
              "nothing."),
        ("box", "key", [
              "**Fluent output is not evidence of understanding.** ELIZA passed for "
              "empathetic with a few dozen rules and no model of meaning at all.",
              "Keep this in mind for everything downstream, including modern language "
              "models: the fluency of a response and the correctness of a response are "
              "independent properties.",
        ]),
        ("p", "The lesson also covers the **Turing test** -- can a human judge "
              "distinguish machine from person in conversation -- and notes the "
              "standing criticism: it measures the ability to imitate, which is not "
              "obviously the same as the ability to think."),
        ("h3", "The bot itself"),
        ("code",
         "import random\n"
         "\n"
         "random_responses = ['That is interesting, please tell me more',\n"
         "                    'I see, do go on',\n"
         "                    'Very interesting',\n"
         "                    'I find that hard to believe']\n"
         "\n"
         "print('Hello, I am Marvin the simple robot. Type \"bye\" to exit.')\n"
         "while True:\n"
         "    user_input = input('> ')\n"
         "    if user_input.lower() == 'bye':\n"
         "        break\n"
         "    print(random.choice(random_responses))"),
        ("p", "Trivial code, but it establishes the baseline that every later NLP "
              "technique has to beat -- and a surprising number of production 'AI' "
              "chatbots are not far from it."),

        ("h1", "2. Lesson 17: the standard NLP tasks"),
        ("p", "Vocabulary lesson. These operations are the building blocks of every "
              "text pipeline, including the ones you will write in lessons 19-20."),
        ("terms", [
            ("Tokenization", "Splitting text into units -- usually words or "
             "subwords. Harder than splitting on spaces: contractions, hyphens, "
             "punctuation and languages without spaces all complicate it."),
            ("Embeddings", "Representing words as vectors of numbers such that "
             "similar words sit near each other. This is what lets a model treat "
             "'excellent' and 'superb' as related rather than as unrelated symbols."),
            ("Parsing & POS tagging", "Determining each word's grammatical role and "
             "how words relate structurally. 'The dog bit the man' and 'The man bit "
             "the dog' have identical words and opposite meanings."),
            ("Word frequencies", "Counting occurrences. The basis of bag-of-words, "
             "and the reason the cuisine dataset from section 4 has the same shape as "
             "text data."),
            ("N-grams", "Sequences of n adjacent words. Captures some local context "
             "that single-word counts throw away -- 'not good' versus 'good'."),
            ("Noun phrase extraction", "Pulling out the things being discussed. Useful "
             "for working out what a review is actually about."),
            ("Sentiment analysis", "Scoring text as positive or negative."),
            ("Inflection & lemmatization", "Reducing word forms to a base form so "
             "'ran', 'running' and 'runs' are counted together. Lemmatization is the "
             "smarter, dictionary-aware version."),
            ("WordNet", "A hand-built database of words and their semantic relations "
             "-- synonyms, hypernyms. Used for lookups where statistics are thin."),
        ]),
        ("box", "key", [
              "**Negation is the classic trap.** Bag-of-words counts 'not' and 'good' "
              "as two independent tokens, so 'not good' looks positive. N-grams and "
              "rule-based scorers like VADER exist largely to handle this class of "
              "problem.",
        ]),
        ("p", "The two libraries used are **NLTK** (comprehensive, academic, verbose) "
              "and **TextBlob** (a friendly wrapper over NLTK for common tasks). "
              "TextBlob does most of the work in lesson 18."),

        ("pagebreak",),
        ("h1", "3. Lesson 18: translation and sentiment"),
        ("h2", "Why translation is hard"),
        ("p", "The lesson opens with a word-by-word translation between English and "
              "Irish and shows it producing nonsense, because word order and idiom do "
              "not survive literal substitution. Naive approaches fail on:"),
        ("bul", [
             "**Word order** -- languages differ in how they arrange subject, verb and "
             "object.",
             "**Idiom** -- 'it's raining cats and dogs' has no literal equivalent.",
             "**Gender and agreement** -- present in many languages, absent in English.",
             "**Ambiguity** -- 'bank' is a riverside or a financial institution, and "
             "only context decides.",
        ]),
        ("p", "This motivates the statistical and neural approaches: learn "
              "translation patterns from large parallel corpora rather than from "
              "hand-written rules."),
        ("h2", "Sentiment with TextBlob"),
        ("p", "The lesson analyses *Pride and Prejudice*, which is a good choice "
              "because Austen's irony gives the tool something genuinely hard to chew "
              "on."),
        ("code",
         "from textblob import TextBlob\n"
         "\n"
         "quote = TextBlob('It is a truth universally acknowledged, that a single man '\n"
         "                 'in possession of a good fortune, must be in want of a wife.')\n"
         "\n"
         "print(quote.sentiment)\n"
         "# Sentiment(polarity=..., subjectivity=...)"),
        ("terms", [
            ("Polarity", "-1 (very negative) to +1 (very positive)."),
            ("Subjectivity", "0 (objective statement of fact) to 1 (personal opinion)."),
        ]),
        ("box", "pitfall", [
              "**Sentiment tools miss irony, sarcasm and context entirely.** Austen's "
              "opening line is a joke at the expense of the sentiment it states, and "
              "TextBlob will read it flatly.",
              "The exercise of finding sentences where the score is obviously wrong "
              "teaches more than the sentences where it is right.",
        ]),

        ("h1", "4. Lessons 19-20: the hotel reviews"),
        ("p", "515,000 reviews of European hotels. This is the largest dataset in the "
              "course by a wide margin, and the lessons are as much about working at "
              "that scale as about NLP."),
        ("h2", "Lesson 19: exploratory analysis"),
        ("p", "Before any modelling, you interrogate the data. The lesson asks "
              "concrete questions and makes you answer them in pandas:"),
        ("bul", [
             "How many rows and columns, and how much memory does that take?",
             "How many distinct hotels are there, and how are reviews distributed "
             "across them?",
             "Do the reviewer nationalities cluster anywhere?",
             "Does the average score column agree with a recomputed average? (It does "
             "not always -- and finding that is the exercise.)",
             "Are there duplicate rows?",
        ]),
        ("code",
         "import pandas as pd\n"
         "import time\n"
         "\n"
         "start = time.time()\n"
         "df = pd.read_csv('../../data/Hotel_Reviews.csv')\n"
         "print('Loading took {} seconds'.format(time.time() - start))\n"
         "\n"
         "print(df.shape)\n"
         "print(df['Hotel_Name'].nunique())"),
        ("box", "key", [
              "**Timing the load is not a gimmick.** At this size, operations you "
              "never thought about start costing minutes. Knowing which of your "
              "operations are expensive is a real skill, and this is where the course "
              "teaches it.",
        ]),
        ("h2", "Lesson 20: filtering and sentiment"),
        ("p", "The heavy lifting. The `Tags` column contains packed strings like "
              "`[' Leisure trip ', ' Couple ', ' Duplex Double Room ', ' Stayed 2 "
              "nights ']`. The lesson unpacks those into clean boolean columns -- trip "
              "type, party composition -- which requires string cleaning at scale."),
        ("p", "Then two important preprocessing steps before sentiment scoring:"),
        ("num", [
             "**Remove stopwords.** 'the', 'a', 'and' carry no sentiment and make up a "
             "large fraction of the text. Dropping them speeds the analysis "
             "substantially.",
             "**Handle the 'No Negative' / 'No Positive' placeholders.** The dataset "
             "uses these literal strings when a reviewer left a field blank. Scored "
             "naively they contaminate results, so they must be replaced with empty "
             "strings.",
        ]),
        ("code",
         "import nltk\n"
         "from nltk.corpus import stopwords\n"
         "from nltk.sentiment.vader import SentimentIntensityAnalyzer\n"
         "\n"
         "nltk.download('vader_lexicon')\n"
         "nltk.download('stopwords')\n"
         "\n"
         "vader = SentimentIntensityAnalyzer()\n"
         "\n"
         "def calc_sentiment(review):\n"
         "    if review == 'No Negative' or review == 'No Positive':\n"
         "        return 0\n"
         "    return vader.polarity_scores(review)['compound']\n"
         "\n"
         "df['neg_sentiment'] = df['Negative_Review'].apply(calc_sentiment)\n"
         "df['pos_sentiment'] = df['Positive_Review'].apply(calc_sentiment)"),
        ("terms", [
            ("VADER", "Valence Aware Dictionary and sEntiment Reasoner. A rule-based "
             "scorer tuned for social media and short reviews. It handles negation, "
             "intensifiers ('very'), capitalisation and punctuation emphasis -- "
             "things a plain word-count model misses entirely."),
            ("compound", "VADER's single summary score, from -1 to +1. Usually the one "
             "you want."),
        ]),
        ("box", "pitfall", [
              "**`df.apply()` over 515,000 rows twice is slow** -- minutes, not "
              "seconds. That is expected. Test your function on `df.head(1000)` first, "
              "confirm it is correct, and only then run the full pass.",
        ]),

        ("h1", "5. Working with data at this size"),
        ("bul", [
             "**Develop on a sample.** `df.sample(5000)` while you write the logic; "
             "full data only for the final run.",
             "**Save intermediate results.** After an expensive filtering step, write "
             "the result to CSV so a kernel restart does not cost you the work.",
             "**Watch memory.** `df.info(memory_usage='deep')` shows the real cost; "
             "object/string columns are far heavier than numeric ones.",
             "**Prefer vectorised pandas operations to `apply` where you can.** "
             "`apply` runs a Python function per row; vectorised operations run in C.",
        ]),

        ("h1", "6. Cheat sheet"),
        ("table",
         ["Task", "Code"],
         [
             ["Sentiment (quick)", "`TextBlob(text).sentiment`"],
             ["Sentiment (tuned)", "`SentimentIntensityAnalyzer().polarity_scores(t)`"],
             ["Download corpora", "`nltk.download('vader_lexicon')`"],
             ["Stopwords", "`stopwords.words('english')`"],
             ["Noun phrases", "`TextBlob(text).noun_phrases`"],
             ["Column-wise apply", "`df['col'].apply(fn)`"],
             ["Unique count", "`df['col'].nunique()`"],
             ["Value counts", "`df['col'].value_counts()`"],
             ["Memory profile", "`df.info(memory_usage='deep')`"],
         ],
         [1.3, 3.9]),

        ("h1", "7. Self-check"),
        ("qa", [
            ("Why does the section begin with a bot that contains no machine learning?",
             "To establish the baseline. ELIZA-style pattern matching produces "
             "convincing conversation with no understanding, which shows that fluency "
             "and comprehension are separate things."),
            ("Why does bag-of-words struggle with 'not good'?",
             "It counts tokens independently, so 'not' and 'good' contribute "
             "separately and the negation is lost. N-grams or rule-based scorers like "
             "VADER handle it."),
            ("What are polarity and subjectivity in TextBlob?",
             "Polarity is negative-to-positive sentiment on [-1, 1]; subjectivity is "
             "fact-to-opinion on [0, 1]."),
            ("Why must 'No Negative' be handled specially in the hotel data?",
             "It is a placeholder for an empty field, not real text. Scoring it as "
             "prose contaminates the sentiment results."),
            ("Why remove stopwords before sentiment analysis?",
             "They carry no sentiment and constitute a large share of the tokens, so "
             "removing them speeds processing considerably without losing signal."),
            ("What makes VADER better suited to reviews than a plain word-count model?",
             "It is rule-based and accounts for negation, intensifiers, "
             "capitalisation and punctuation."),
        ]),
    ],
}


# ==========================================================================
# 07 - TIME SERIES
# ==========================================================================

S7 = {
    "filename": "07-Notes-Time-Series.pdf",
    "accent": "#1f6f8b",
    "eyebrow": "Section 7  |  Lessons 21-23",
    "title": "Time Series Forecasting",
    "subtitle": "The section where shuffling your data becomes cheating: ARIMA and SVR "
                "on world energy consumption.",
    "toc": [
        ("1", "Why time series is different"),
        ("2", "Lesson 21: the vocabulary"),
        ("3", "Splitting data that has an order"),
        ("4", "Lesson 22: ARIMA"),
        ("5", "Lesson 23: SVR"),
        ("6", "Evaluating a forecast"),
        ("7", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `7-TimeSeries/1-Introduction`, `2-ARIMA`, `3-SVR`. Data: "
        "`7-TimeSeries/data/energy.csv` -- hourly electrical load. Shared helpers live "
        "in `7-TimeSeries/common/utils.py`.",
        "**The hardest section in the course.** Each lesson has a `working/notebook.ipynb` "
        "to fill in and a `solution/notebook.ipynb`.",
    ],
    "blocks": [
        ("h1", "1. Why time series is different"),
        ("p", "Every model so far rested on an assumption nobody stated: that rows are "
              "independent, and shuffling them changes nothing. For a time series that "
              "assumption is false in a way that invalidates the entire method."),
        ("box", "key", [
              "**In a time series, the order is the information.** Today's energy "
              "demand depends on yesterday's. Shuffle the rows and you destroy the "
              "only signal you were trying to model.",
              "Worse, you *leak the future into the past*: a random split puts "
              "tomorrow's reading in the training set and yesterday's in the test set. "
              "The model scores brilliantly and is worthless, because at prediction "
              "time the future is not available.",
        ]),
        ("p", "This single fact drives everything else in the section -- how you "
              "split, how you validate, and why `train_test_split(shuffle=True)`, your "
              "reflex since lesson 7, is now a bug."),

        ("h1", "2. Lesson 21: the vocabulary"),
        ("terms", [
            ("Trend", "The long-run direction -- consumption rising decade over "
             "decade."),
            ("Seasonality", "Repeating cycles at fixed periods. Energy data has "
             "several at once: daily (day/night), weekly (workday/weekend), and "
             "annual (heating/cooling)."),
            ("Outliers", "One-off deviations -- a storm, a strike, a stadium event."),
            ("Long-run cycle", "Multi-year swings not tied to the calendar, such as "
             "economic cycles."),
            ("Constant variance", "Whether the size of the fluctuations stays stable "
             "over time. Many methods assume it does."),
            ("Abrupt changes", "Structural breaks -- a new tariff, a new large "
             "customer -- where the underlying process itself changes."),
            ("Stationarity", "A series whose statistical properties (mean, variance) "
             "do not change over time. ARIMA requires it, which is what the 'I' is "
             "for."),
        ]),
        ("p", "The lesson has you load `energy.csv`, plot the whole series, then plot "
              "a single month and a single week. Each zoom level exposes a different "
              "cycle, and seeing all three is the point."),
        ("code",
         "import pandas as pd\n"
         "import matplotlib.pyplot as plt\n"
         "\n"
         "energy = pd.read_csv('../../data/energy.csv', parse_dates=['timestamp'],\n"
         "                     index_col='timestamp')\n"
         "\n"
         "energy.plot(figsize=(15, 5))\n"
         "energy['2014-07-01':'2014-07-07'].plot(figsize=(15, 5))   # one week"),
        ("box", "key", [
              "**A datetime index is the enabling trick.** Once the index is "
              "datetimes, pandas lets you slice by date string, resample to a "
              "different frequency, and plot against a real time axis -- all of which "
              "you need constantly in this section.",
        ]),

        ("h1", "3. Splitting data that has an order"),
        ("p", "The split is by **date**, not at random. Everything before a cutoff "
              "trains; everything after tests. This mirrors reality: you have the "
              "past, you want the future."),
        ("code",
         "train_start_dt = '2014-11-01 00:00:00'\n"
         "test_start_dt  = '2014-12-30 00:00:00'\n"
         "\n"
         "train = energy.copy()[(energy.index >= train_start_dt)\n"
         "                      & (energy.index < test_start_dt)][['load']]\n"
         "test  = energy.copy()[energy.index >= test_start_dt][['load']]"),
        ("h3", "Scaling, and a subtlety"),
        ("code",
         "from sklearn.preprocessing import MinMaxScaler\n"
         "\n"
         "scaler = MinMaxScaler()\n"
         "train['load'] = scaler.fit_transform(train)\n"
         "test['load']  = scaler.transform(test)      # transform only, never fit"),
        ("box", "pitfall", [
              "**Fit the scaler on training data only.** Calling `fit_transform` on "
              "the test set lets its minimum and maximum -- facts about the future -- "
              "influence the transformation. That is data leakage, and it is subtle "
              "enough to survive code review.",
              "The rule generalises: every transformation is fitted on train and "
              "merely applied to test.",
        ]),
        ("h3", "Walk-forward validation"),
        ("p", "The honest way to evaluate a forecaster. Predict one step ahead, then "
              "reveal the true value, add it to the history, and predict the next "
              "step. This simulates how the model would actually be used, and it is "
              "what the ARIMA lesson implements."),

        ("pagebreak",),
        ("h1", "4. Lesson 22: ARIMA"),
        ("p", "ARIMA is the classical statistical forecaster. The name is an acronym "
              "for its three components, and each has a parameter."),
        ("terms", [
            ("AR -- AutoRegressive (p)", "Predict from the series' own recent values. "
             "p is how many past observations to use."),
            ("I -- Integrated (d)", "Difference the series (subtract the previous "
             "value from each value) to remove trend and make it stationary. d is how "
             "many times to do it."),
            ("MA -- Moving Average (q)", "Model the error as a combination of recent "
             "forecast errors. q is how many."),
        ]),
        ("box", "math", [
              "Written **ARIMA(p, d, q)**. The lesson uses **SARIMAX**, which adds two "
              "things: **S** for seasonal -- a second set of (P, D, Q) parameters "
              "operating at the seasonal period -- and **X** for exogenous variables, "
              "outside inputs such as temperature.",
              "Energy data has strong daily seasonality, so the seasonal component is "
              "not optional here.",
        ]),
        ("code",
         "from statsmodels.tsa.statespace.sarimax import SARIMAX\n"
         "\n"
         "order = (4, 1, 0)                  # (p, d, q)\n"
         "seasonal_order = (1, 1, 0, 24)     # (P, D, Q, period) -- 24 hourly steps\n"
         "\n"
         "model = SARIMAX(endog=train, order=order, seasonal_order=seasonal_order)\n"
         "results = model.fit()\n"
         "print(results.summary())"),
        ("p", "Choosing (p, d, q) properly involves autocorrelation plots and "
              "information criteria, and is beyond this course's scope. The lesson "
              "supplies values and suggests you experiment. That is a reasonable place "
              "to stop at this level."),
        ("box", "check", [
              "**What you must take from lesson 22** is not how to select p, d and q. "
              "It is: what stationarity means and why differencing produces it, why "
              "seasonality needs explicit modelling, and how walk-forward validation "
              "works.",
        ]),

        ("h1", "5. Lesson 23: SVR"),
        ("p", "The same forecasting problem, attacked with machine learning instead of "
              "statistics. **Support Vector Regressor** is the regression form of the "
              "SVC you met in lesson 12 -- same maximum-margin machinery, adapted to "
              "predict a continuous value."),
        ("h3", "The reframing that makes it work"),
        ("p", "An SVR has no concept of time. To use one, you convert the series into "
              "an ordinary supervised problem with a **sliding window**: the previous "
              "n readings become the features, and the next reading becomes the "
              "target."),
        ("box", "key", [
              "With a window of 5, the row `[t-5, t-4, t-3, t-2, t-1] -> t` is just a "
              "regression example. Slide the window across the series and you have a "
              "normal feature matrix.",
              "**This trick generalises.** Any regressor -- random forest, gradient "
              "boosting, a neural network -- can forecast a time series once you frame "
              "it this way. It is the bridge between the two halves of this section.",
        ]),
        ("code",
         "import numpy as np\n"
         "from sklearn.svm import SVR\n"
         "\n"
         "timesteps = 5\n"
         "\n"
         "# build overlapping windows, then split into X (past) and y (next value)\n"
         "train_data = np.array([train_values[i:i + timesteps]\n"
         "                       for i in range(len(train_values) - timesteps + 1)])\n"
         "x_train, y_train = train_data[:, :timesteps - 1], train_data[:, -1]\n"
         "\n"
         "model = SVR(kernel='rbf', gamma=0.5, C=10, epsilon=0.05)\n"
         "model.fit(x_train, y_train[:, 0])"),
        ("terms", [
            ("kernel='rbf'", "Allows a non-linear relationship between the window and "
             "the next value."),
            ("C", "Regularisation. Larger C fits the training data harder and risks "
             "overfitting."),
            ("gamma", "How far a single training point's influence reaches. Large "
             "gamma means very local influence -- and overfitting."),
            ("epsilon", "The width of the tube around the prediction inside which "
             "errors are not penalised at all. This is what makes it *support vector* "
             "regression."),
        ]),
        ("box", "pitfall", [
              "**Remember to invert the scaling before you report error.** Predictions "
              "come back in scaled space; an RMSE computed there is in arbitrary units "
              "and means nothing to anyone. Call `scaler.inverse_transform` on both "
              "predictions and actuals first.",
        ]),

        ("h1", "6. Evaluating a forecast"),
        ("p", "The section uses **MAPE** -- mean absolute percentage error -- as its "
              "headline metric."),
        ("terms", [
            ("MAPE", "Average of |actual - predicted| / |actual|, as a percentage. "
             "Scale-free and immediately interpretable: 'we are typically 4% off'."),
            ("Caveat", "MAPE is undefined when an actual value is zero and becomes "
             "unstable when values are near zero. Fine for energy load, which never "
             "hits zero; dangerous for demand data that does."),
            ("RMSE", "Root mean squared error, in the original units. Punishes large "
             "misses harder than MAPE does."),
        ]),
        ("box", "key", [
              "**Always compare against a naive baseline.** The obvious one for a "
              "seasonal series: predict that this hour equals the same hour "
              "yesterday. Many sophisticated models fail to beat it, and if yours does "
              "not, you have learned something important before deploying anything.",
        ]),

        ("h1", "7. Self-check"),
        ("qa", [
            ("Why is `train_test_split(X, y, shuffle=True)` wrong for a time series?",
             "It puts future observations in the training set and past ones in the "
             "test set, leaking information that would not exist at prediction time."),
            ("What does the 'I' in ARIMA do, and why?",
             "It differences the series to remove trend and make it stationary, which "
             "the AR and MA components require."),
            ("Why does the energy data need a seasonal component?",
             "It has strong repeating daily and weekly cycles that a non-seasonal "
             "model cannot represent."),
            ("How do you turn a time series into a problem an SVR can solve?",
             "A sliding window: the previous n values become features and the next "
             "value becomes the target."),
            ("Why fit the scaler only on the training data?",
             "Fitting on test data lets future minimum and maximum values influence "
             "the transformation, which is leakage."),
            ("Your model achieves 6% MAPE. Is that good?",
             "Unanswerable alone. Compare it against a naive baseline such as "
             "'same hour yesterday'. If the baseline gets 7%, your model has added "
             "almost nothing."),
        ]),
    ],
}


# ==========================================================================
# 08 - REINFORCEMENT LEARNING
# ==========================================================================

S8 = {
    "filename": "08-Notes-Reinforcement-Learning.pdf",
    "accent": "#7a3b8f",
    "eyebrow": "Section 8  |  Lessons 24-25",
    "title": "Reinforcement Learning",
    "subtitle": "Learning from consequences instead of examples: Q-Learning in the "
                "Peter and the Wolf world, then balancing a pole in Gym.",
    "toc": [
        ("1", "A third kind of learning"),
        ("2", "The Peter and the Wolf world"),
        ("3", "The Bellman equation"),
        ("4", "Exploration versus exploitation"),
        ("5", "Lesson 25: CartPole and discretization"),
        ("6", "Hyperparameters and debugging"),
        ("7", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `8-Reinforcement/1-QLearning`, `2-Gym`.",
        "**Version note:** the lessons import `gym`, which is now maintained as "
        "`gymnasium`. Install `gymnasium` and note that `env.step()` returns five "
        "values (`obs, reward, terminated, truncated, info`) where the lesson code "
        "expects four.",
    ],
    "blocks": [
        ("h1", "1. A third kind of learning"),
        ("p", "Supervised learning needs labelled examples. Unsupervised learning "
              "needs none but finds only structure. Reinforcement learning occupies a "
              "third position: no labelled examples, but a **reward signal** that says "
              "how well things are going."),
        ("terms", [
            ("Agent", "The learner and decision-maker. Peter, or the cart."),
            ("Environment", "Everything the agent interacts with. The board, or the "
             "physics simulation."),
            ("State", "A description of the current situation. Peter's coordinates, "
             "or the pole's angle and velocity."),
            ("Action", "A choice available to the agent. Move up/down/left/right, or "
             "push left/right."),
            ("Reward", "A scalar returned after each action. The whole learning signal."),
            ("Policy", "The agent's strategy -- a mapping from state to action. This "
             "is what gets learned."),
            ("Episode", "One run from start to termination."),
        ]),
        ("box", "key", [
              "**Nobody tells the agent the right action.** It tries something, "
              "observes a reward, and adjusts. The difficulty is *credit assignment*: "
              "when a reward arrives after twenty actions, which of those twenty "
              "deserves the credit?",
              "Q-Learning's answer to that question is the content of this section.",
        ]),

        ("h1", "2. The Peter and the Wolf world"),
        ("p", "A grid world. Peter must reach the apple while avoiding the wolf; water "
              "and trees block movement. The reward function encodes what we want:"),
        ("bul", [
             "Reaching the apple: a large positive reward.",
             "Meeting the wolf: a large negative reward, and the episode ends.",
             "An ordinary step: a small negative reward, which is what makes Peter "
             "prefer short routes over long ones.",
        ]),
        ("box", "pitfall", [
              "**The reward function is the specification, and agents exploit it "
              "literally.** With no per-step penalty, wandering forever costs nothing "
              "and Peter may never learn to hurry.",
              "This is the general problem of *reward hacking*: the agent optimises "
              "exactly what you wrote, which is often not what you meant.",
        ]),
        ("h3", "The random walk baseline"),
        ("p", "The lesson first has Peter move at random and measures how often he "
              "succeeds. This is the number every trained policy must beat, and "
              "establishing it before training is good practice in any ML setting."),

        ("h1", "3. The Bellman equation"),
        ("p", "The **Q-table** is the heart of the method: a table with one row per "
              "state and one column per action, holding Q(s, a) -- the expected total "
              "future reward of taking action a in state s and behaving well "
              "thereafter."),
        ("p", "Learning means filling in that table. The update rule is:"),
        ("box", "math", [
              "**Q(s, a)  <-  (1 - alpha) * Q(s, a)  +  alpha * (r + gamma * max Q(s', a'))**",
              "Read it as a blend. The new estimate is the old estimate, nudged toward "
              "a better one.",
              "**alpha** (learning rate) sets how big the nudge is. **r** is the "
              "immediate reward. **gamma** (discount factor) sets how much future "
              "reward counts relative to immediate reward. **max Q(s', a')** is the "
              "value of the best action available from the state you landed in.",
        ]),
        ("p", "That last term is what solves credit assignment. Value flows backwards: "
              "the state next to the apple learns it is good because the apple is "
              "good, then the state before that learns it is good because it leads "
              "somewhere good, and so on outward."),
        ("terms", [
            ("gamma near 0", "Myopic. Only immediate reward matters."),
            ("gamma near 1", "Far-sighted. Distant rewards count almost as much as "
             "immediate ones. Typically 0.9-0.99."),
            ("alpha near 0", "Learns very slowly; the table barely moves."),
            ("alpha near 1", "Overwrites everything with the latest experience; "
             "unstable and forgetful."),
        ]),
        ("code",
         "import numpy as np\n"
         "\n"
         "Q = np.ones((height, width, len(actions)), dtype=float) * 1.0 / len(actions)\n"
         "\n"
         "alpha, gamma = 0.3, 0.9\n"
         "\n"
         "# one learning step\n"
         "old_value = Q[state][action]\n"
         "next_max  = np.max(Q[next_state])\n"
         "Q[state][action] = (1 - alpha) * old_value + alpha * (reward + gamma * next_max)"),

        ("pagebreak",),
        ("h1", "4. Exploration versus exploitation"),
        ("p", "A dilemma with no clean solution. **Exploit** and the agent takes the "
              "best action it currently knows, which may be a mediocre local optimum "
              "it never escapes. **Explore** and it tries something random, which may "
              "waste a step or may discover something far better."),
        ("box", "key", [
              "The standard resolution is **epsilon-greedy**: with probability "
              "epsilon act randomly, otherwise act greedily. Start epsilon high (the "
              "agent knows nothing, so exploring is cheap) and decay it over training "
              "(the agent knows a lot, so exploiting is sensible).",
              "The lesson's variant selects actions probabilistically in proportion to "
              "their Q-values, which achieves the same balance more smoothly.",
        ]),
        ("p", "This tension is not exclusive to RL. It is the same trade-off as trying "
              "a new restaurant versus returning to one you like."),

        ("h1", "5. Lesson 25: CartPole and discretization"),
        ("p", "The second lesson moves to **OpenAI Gym**, a standard library of RL "
              "environments with a uniform interface. The task is CartPole: keep a "
              "pole balanced upright by pushing the cart left or right."),
        ("code",
         "import gym\n"
         "\n"
         "env = gym.make('CartPole-v1')\n"
         "obs = env.reset()\n"
         "\n"
         "for _ in range(100):\n"
         "    env.render()\n"
         "    obs, rew, done, info = env.step(env.action_space.sample())\n"
         "    if done:\n"
         "        obs = env.reset()\n"
         "env.close()"),
        ("p", "The observation is four continuous numbers: cart position, cart "
              "velocity, pole angle, pole angular velocity."),
        ("box", "key", [
              "**Here is the problem.** A Q-table needs one row per state. With four "
              "*continuous* values there are infinitely many states, so the table "
              "cannot exist.",
              "The lesson's fix is **discretization**: chop each continuous dimension "
              "into bins, so the state becomes a tuple of bin indices and the table "
              "becomes finite again.",
        ]),
        ("code",
         "def discretize(x):\n"
         "    return tuple((x / np.array([0.25, 0.25, 0.01, 0.1])).astype(int))"),
        ("p", "The bin widths are a real design decision. Too coarse and genuinely "
              "different situations collapse into one state, so the agent cannot tell "
              "them apart. Too fine and the table explodes, most states are visited "
              "once or never, and nothing is learned."),
        ("box", "pitfall", [
              "**Discretization is why tabular Q-Learning does not scale.** Add "
              "dimensions and the table grows exponentially -- the curse of "
              "dimensionality in its purest form.",
              "The real-world answer is to replace the table with a function "
              "approximator that generalises across states, usually a neural network. "
              "That is Deep Q-Learning, and it is the natural next topic after this "
              "course.",
        ]),

        ("h1", "6. Hyperparameters and debugging"),
        ("p", "RL training is far noisier than supervised training. Reward goes up, "
              "then collapses, then recovers. The lesson has you plot the running "
              "average reward, which is the only way to see the trend through the "
              "noise."),
        ("table",
         ["Symptom", "Likely cause", "Try"],
         [
             ["Reward never improves", "Agent is not exploring, or the reward is too "
              "sparse to learn from", "Raise epsilon; check the reward is actually "
              "being returned"],
             ["Improves then collapses", "Learning rate too high; recent experience "
              "overwrites what was learned", "Lower alpha; decay it over time"],
             ["Learns slowly but steadily", "Normal", "Run more episodes"],
             ["Good in training, poor when watched", "You are still acting randomly at "
              "evaluation time", "Set epsilon to 0 when demonstrating the policy"],
         ],
         [1.8, 2.3, 1.9]),
        ("box", "check", [
              "**You understand this section when** you can explain, in one sentence "
              "each, what alpha does, what gamma does, why the max term makes value "
              "propagate backwards, and why a continuous state space breaks a Q-table.",
        ]),

        ("h1", "7. Self-check"),
        ("qa", [
            ("What does a Q-table entry Q(s, a) represent?",
             "The expected total future reward from taking action a in state s and "
             "acting well afterwards."),
            ("What does the discount factor gamma control?",
             "How much future rewards count relative to immediate ones. Near 0 is "
             "myopic; near 1 is far-sighted."),
            ("Why does a small negative reward per step help?",
             "It makes the agent prefer shorter routes; without it, wandering costs "
             "nothing."),
            ("What is the exploration/exploitation dilemma?",
             "Acting on current knowledge may trap the agent in a mediocre strategy; "
             "acting randomly may waste effort but can discover better ones."),
            ("Why must CartPole's state be discretized for tabular Q-Learning?",
             "The observations are continuous, so there are infinitely many states and "
             "no finite table can index them."),
            ("Your agent performs well in training but badly when you watch it. Why?",
             "You are probably still taking random exploratory actions. Set epsilon to "
             "zero for evaluation."),
        ]),
    ],
}


# ==========================================================================
# 09 - REAL WORLD
# ==========================================================================

S9 = {
    "filename": "09-Notes-Real-World.pdf",
    "accent": "#3f5566",
    "eyebrow": "Section 9  |  Postscript, lessons 26-27",
    "title": "ML in the Real World",
    "subtitle": "Where classical machine learning actually earns its keep, and how to "
                "debug a model you are about to trust.",
    "toc": [
        ("1", "Classical ML is not obsolete"),
        ("2", "Applications by industry"),
        ("3", "Model debugging: the four questions"),
        ("4", "The Responsible AI dashboard"),
        ("5", "Closing the loop with lesson 3"),
        ("6", "Where to go next"),
        ("7", "Self-check"),
    ],
    "cover_note": [
        "Lessons: `9-Real-World/1-Applications`, `2-Debugging-ML-Models`.",
        "Discussion lessons with no notebooks to complete -- but lesson 27 is the "
        "professional counterpart to lesson 3's ethics, and worth real attention.",
    ],
    "blocks": [
        ("h1", "1. Classical ML is not obsolete"),
        ("p", "Deep learning gets the coverage, but the methods in this course run an "
              "enormous share of deployed systems. The reasons are practical:"),
        ("bul", [
             "**They work on small data.** Neural networks are data-hungry; a gradient "
             "boosted tree is competitive with thousands of rows, not millions.",
             "**They are interpretable.** You can show a regulator a regression "
             "coefficient or a decision path. 'The network said so' does not satisfy a "
             "credit-decision audit.",
             "**They are cheap.** Training is minutes on a laptop, not hours on a GPU "
             "cluster, and inference costs almost nothing.",
             "**They win on tabular data.** For rows-and-columns problems -- which is "
             "most business data -- tree ensembles remain at or near the top.",
        ]),
        ("box", "key", [
              "**Model choice is an engineering decision, not a fashion one.** The "
              "right question is which method meets the accuracy, latency, cost, and "
              "explainability constraints of the actual problem.",
        ]),

        ("h1", "2. Applications by industry"),
        ("table",
         ["Domain", "Application", "Typical method"],
         [
             ["Finance", "Credit card fraud detection -- highly imbalanced, needs "
              "millisecond decisions", "Classification with heavy imbalance handling "
              "(section 4)"],
             ["Finance", "Wealth management and portfolio risk", "Regression and time "
              "series (sections 2, 7)"],
             ["Education", "Predicting which students are at risk of dropping out",
              "Classification (section 4)"],
             ["Education", "Detecting plagiarism and essay scoring", "NLP (section 6)"],
             ["Retail", "Personalisation and recommendation", "Clustering plus "
              "classification (sections 4, 5)"],
             ["Retail", "Inventory and demand forecasting", "Time series (section 7)"],
             ["Healthcare", "Managing clinical trials and predicting readmission",
              "Classification (section 4)"],
             ["Energy", "Load forecasting for grid management", "ARIMA / SVR "
              "(section 7)"],
             ["Ecology", "Species and habitat modelling", "Classification, clustering"],
         ],
         [1.1, 2.6, 2.0]),
        ("p", "Notice that every row maps to something you have now built. That "
              "mapping is the actual point of the lesson: the exercises were not toys "
              "with real analogues elsewhere -- they were the real methods, on smaller "
              "data."),
        ("box", "pitfall", [
              "**Fraud detection is the canonical imbalance trap.** If 0.1% of "
              "transactions are fraudulent, a model that always says 'legitimate' is "
              "99.9% accurate and completely useless. Everything lesson 10 taught "
              "about SMOTE and everything lesson 8 taught about precision and recall "
              "exists for this situation.",
        ]),

        ("h1", "3. Model debugging: the four questions"),
        ("p", "Lesson 27 is the most professionally valuable in the postscript. A "
              "single aggregate accuracy number hides almost everything that matters. "
              "Responsible model assessment asks four questions instead."),
        ("h3", "1. Where does the model fail?"),
        ("p", "**Error analysis.** Aggregate accuracy averages over everyone. A model "
              "at 89% overall might be at 96% for one cohort and 61% for another. "
              "Error analysis partitions the data and finds the regions with "
              "disproportionate error, so failure is localised rather than averaged "
              "away."),
        ("h3", "2. How does it perform across groups?"),
        ("p", "**Model overview.** Break the metrics down by cohort -- age band, "
              "region, device, language. This is where fairness problems become "
              "visible as numbers rather than suspicions."),
        ("h3", "3. What is in the training data?"),
        ("p", "**Data analysis.** Under- and over-representation in the training set "
              "propagates directly into model behaviour. If a group is 2% of your "
              "training data, the model had little opportunity to learn about them and "
              "will likely serve them worse."),
        ("h3", "4. Why did it predict that?"),
        ("p", "**Interpretability.** Which features drove a prediction, globally and "
              "for a specific case? This surfaces spurious correlations and is often a "
              "regulatory requirement in lending, hiring and healthcare."),
        ("box", "key", [
              "**Aggregate metrics are a summary, not an assessment.** Two models with "
              "identical accuracy can distribute their errors completely differently, "
              "and the distribution is usually what determines whether a model is fit "
              "to deploy.",
        ]),

        ("h1", "4. The Responsible AI dashboard"),
        ("p", "Azure's RAI dashboard packages these four analyses into one interface: "
              "error analysis, model overview and fairness metrics, data analysis, and "
              "interpretability. You do not need Azure to apply the ideas -- open "
              "libraries cover the same ground -- but the framing is worth adopting "
              "whatever your tooling."),
        ("bul", [
             "**Error analysis** -- a tree view that finds the data cohorts where "
             "error concentrates.",
             "**Model overview** -- performance metrics sliced by cohort.",
             "**Data analysis** -- distribution and representation checks on the "
             "training set.",
             "**Feature importance** -- global drivers, plus per-prediction "
             "explanations.",
             "**Counterfactuals** -- the smallest change to an input that would flip "
             "the prediction. 'Your loan would have been approved with 3,000 more "
             "income' is both an explanation and an actionable one.",
        ]),

        ("h1", "5. Closing the loop with lesson 3"),
        ("p", "Lesson 3 asked you to care about fairness. Lesson 27 gives you the "
              "instruments to measure it. Together they form the argument that "
              "responsible ML is a practice rather than a sentiment:"),
        ("num", [
             "Establish who could be harmed, and how, before training anything.",
             "Check the training data for representation gaps.",
             "Evaluate per cohort, never on aggregate alone.",
             "Explain predictions, especially the consequential ones.",
             "Monitor after deployment -- distributions drift and a model that was "
             "fair at launch may not stay fair.",
             "Keep a human accountable for outcomes.",
        ]),
        ("box", "check", [
              "**A good final exercise:** take any model you built in this course and "
              "run steps 2-4 on it. Split the cuisine classifier's accuracy by cuisine "
              "and see which one it is worst at. That is error analysis, and you can "
              "do it in three lines of pandas.",
        ]),

        ("h1", "6. Where to go next"),
        ("table",
         ["If you want to...", "Go to"],
         [
             ["Understand what is inside the algorithms", "An implement-from-scratch "
              "course or repo -- write the gradient descent you have only called"],
             ["Learn deep learning", "Microsoft's *AI for Beginners*, or fast.ai; the "
              "repo's own `PyTorch_Fundamentals.ipynb` is a starting point"],
             ["Get better at the data half", "Microsoft's *Data Science for "
              "Beginners*; deeper pandas and SQL"],
             ["Practise on real problems", "Kaggle tabular competitions -- exactly the "
              "shape this course prepared you for"],
             ["Ship models properly", "MLOps: experiment tracking, model registries, "
              "monitoring, CI for models"],
             ["Go deeper on NLP", "Hugging Face's course -- transformers pick up "
              "precisely where section 6 stops"],
         ],
         [1.6, 3.6]),
        ("p", "The most valuable next step for most people is not another course. It "
              "is one end-to-end project on data you personally care about, carried "
              "all the way from a messy CSV to something another person can use. "
              "That is the loop this course taught you six times."),

        ("h1", "7. Self-check"),
        ("qa", [
            ("Give three reasons a bank might choose logistic regression over a neural "
             "network for credit decisions.",
             "Interpretability for regulators, adequate performance on tabular data, "
             "and far lower cost to train, serve and maintain."),
            ("Why is 99.9% accuracy a red flag in fraud detection?",
             "Fraud is rare, so predicting 'not fraud' always achieves it while "
             "catching nothing. Precision and recall on the fraud class are the real "
             "metrics."),
            ("What does error analysis add over an aggregate accuracy score?",
             "It shows where errors concentrate, revealing cohorts the model serves "
             "badly that an average hides."),
            ("Why does under-representation in training data matter at deployment?",
             "The model had little opportunity to learn about that group and will "
             "generally perform worse for them, which is an equity problem as well as "
             "a technical one."),
            ("What is a counterfactual explanation?",
             "The smallest change to an input that would have changed the prediction "
             "-- both an explanation and actionable advice."),
            ("Why should monitoring continue after deployment?",
             "Data distributions drift over time, so a model that was accurate and "
             "fair at launch can degrade on both counts."),
        ]),
    ],
}


DOCS = [PLAN, S1, S2, S3, S4, S5, S6, S7, S8, S9]
