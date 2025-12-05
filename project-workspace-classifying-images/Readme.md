# Excercise files: 

Open the below files to continue with this excercise: 

- [classify_images.py](../data/classify_images.py)



## Purpose of This Workspace

The purpose of this workspace is to implement the core functionality of the image classification system by completing the classify_images.py script.
In this step, the focus is on:

    * Classifying all pet images in the dataset
    * Extracting real labels from image filenames
    * Comparing real labels with classifier labels
    * Determining whether the classifier correctly identifies the breed of each dog
    * Recording match/mismatch information for later analysis

This forms the foundation for subsequent steps such as adjusting results, calculating statistics, and evaluating model performance.



## What I Implemented

In this exercise, I completed and executed the classify_images.py script to perform the following tasks:

- Iterated through all pet image filenames

    * Loaded each image
    * Extracted the true pet label using the helper function get_pet_labels()

- Classified each image using the selected CNN architecture

    * Used the classifier() function provided in the project framework
    * Generated the predicted label for each image

- Processed and cleaned classifier output

    * Converted classifier labels to lowercase
    * Removed whitespace and formatting inconsistencies
    * Standardized label formatting for comparison

- Compared predicted labels with real pet labels

    * Checked if the predicted breed matched the actual breed
    * Stored the match result (1 for match, 0 for no match)

- Updated the results dictionary

    * Added classifier label to the dictionary
    * Included match/mismatch indicators
    * Prepared results for later statistical evaluation

This implementation is essential for the final pipeline, enabling each image to be evaluated consistently and accurately.



## What I Learned

During this workspace, I gained practical experience with:

    * How image classification results are generated and interpreted
    * The importance of normalizing text output (lowercasing, trimming spaces)
    * How filename-based labels can be extracted and used for comparison
    * How a results dictionary is structured and expanded to include model predictions
    * How to verify correctness by comparing predicted and true labels
    * The foundational logic behind model accuracy, which later feeds into statistics and evaluation

This exercise strengthened my understanding of how CNN models operate in a real-world classification scenario.



## Files Used in This Exercise

- classify_images.py

This is the primary file completed in this workspace.
The script:

    * Reads the list of image filenames
    * Extracts the ground-truth labels
    * Runs the classifier on each image
    * Compares real and predicted labels
    * Updates the shared results dictionary

It is the core functionality that enables the entire classification pipeline.



## Summary

In this workspace, I implemented the essential logic required for classifying pet images using a CNN model. I extracted real labels, generated classifier predictions, matched results, and populated the results dictionary.
This step is foundational for the remaining project stages, where results will be adjusted, statistics calculated, timing measured, and final evaluation performed.