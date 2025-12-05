# Excercise files: 

Open the below files to continue with this excercise: 

- [adjust_results4_isadog.py](../data/adjust_results4_isadog.py)

- [adjust_results4_isadog_hints.py](../data/adjust_results4_isadog_hints.py)



## Purpose of this workspace

This part of the project focuses on adjusting the results returned by the image classifier.
After the model provides a predicted label, we need to determine:

- Whether the pet label (ground truth) represents a dog
- Whether the classifier label represents a dog
- Whether the classifier correctly identified:

    * a dog vs. non-dog
    * the correct dog breed

This process uses the reference file dognames.txt to decide which textual labels should be treated as “dog” names.



## What I implemented

I completed the adjust_results4_isadog.py logic and used the hints file as guidance. Main steps:

- Load dog names

    * Read every line of dognames.txt.
    * Clean lines (strip whitespace, lower-case) and store dog names in a set for fast lookups.

- Iterate through classification results

1. For each image (key) in results_dic, read the existing values:

    * index 0: pet image label (string)
    * index 1: classifier label (string)
    * index 2: match flag (1 if labels match, 0 otherwise)

2. Determine whether the pet label exists in the dog-name set → pet-is-dog flag (1/0).

3. Determine whether the classifier label (or any of the comma-separated parts of it) exists in the dog-name set → classifier-is-dog flag (1/0).

- Update the results dictionary

Extend each results_dic[filename] list by adding two new values:

    * index 3: pet label is-a-dog (1 if dog, else 0)
    * index 4: classifier label is-a-dog (1 if dog, else 0)

- (Optional) Use flags to evaluate cases

These flags will later be used by calculates_results_stats.py and print_results.py to compute counts and percentages for:

    * n_correct_dogs, n_correct_notdogs, n_correct_breed, etc.



## What I learned

Working on this workspace taught me several important lessons:

- Integrating reference data
I reinforced how to safely read and normalize an external text file (dognames.txt) so that textual comparisons are reliable.

- Dictionary augmentation
I practiced adding new, consistent fields to an existing results dictionary without breaking downstream code that relies on indexes.

- Separation of concerns
I learned why it's important to separate:

    * Dog vs non-dog classification (a binary decision), from
    * Breed-level accuracy (a finer-grained decision).
    This separation makes statistics and debugging much clearer.

- Robust string handling
I handled classifier outputs that may contain multiple comma-separated names (e.g., "boston bull, boston terrier") and normalized them for membership checks.

- Performance note
Putting dog names in a set provides O(1) average lookup time, which is important when the results dictionary grows large.



## Files used in this exercise

- adjust_results4_isadog.py — main implementation file where the results dictionary is augmented.

- adjust_results4_isadog_hints.py — instructor-provided hints and scaffold that guided the implementation.

- dognames.txt — the canonical list of dog names used for membership checks.

- check_images.py (caller) — runs the pipeline and supplies the results_dic to be adjusted.



## Summary

In this workspace I implemented the crucial intermediate step that converts raw classifier outputs into structured signals used for final evaluation. Specifically:

- I produced a robust routine that reads dognames.txt, normalizes text, and loads dog names into a set for efficient membership tests.

- I examined each image’s true label and classifier label, determined whether each label corresponds to a dog, and appended two binary indicators (pet_is_dog, classifier_is_dog) to the results_dic.

- These new flags enable accurate calculation of counts and percentages for tasks such as:

    * total dog images (n_dogs_img),
    * correct dog identification (n_correct_dogs),
    * correct non-dog identification (n_correct_notdogs),
    * and correct breed classification (n_correct_breed).

Why this matters: separating “is-a-dog” detection from breed detection allows the evaluation pipeline to answer distinct and important questions — for example, whether the model can recognize a dog at all (useful for safety/segmentation), versus whether it can label the breed correctly (useful for fine-grained recognition). By implementing this adjustment step cleanly and efficiently, the rest of the pipeline (statistics calculation and reporting) becomes straightforward, reliable, and easy to interpret.

