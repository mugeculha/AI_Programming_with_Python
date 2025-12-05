# Excercise files: 

Open the below files to continue with this excercise: 

- [calculates_results_stats.py](../data/calculates_results_stats.py)

- [calculates_results_stats_hints.py](../data/calculates_results_stats_hints.py)



## Purpose of this workspace

This part of the project focuses on calculating overall statistics based on the results obtained from image classification and label adjustment.

After the image labels and classifier predictions have been processed, we need to compute a set of statistics that summarize:

    * Overall classification performance
    * Dog vs. non-dog accuracy
    * Breed classification accuracy
    * Total number of images, dog images, and non-dog images

This helps evaluate how well a chosen model architecture performs on the dataset.



## What I implemented

In this stage, I opened the file calculates_results_stats.py and implemented the following steps:

 - Count total images
 I counted the total number of pet images processed.

 - Count dog and non-dog images
 Using the flags added in the adjusting step (is-a-dog fields), I computed:

    * Number of dog images
    * Number of non-dog images

- Count correct classifications
I calculated:

    * Number of correct dog predictions
    * Number of correct non-dog predictions
    * Number of correctly classified dog breeds

- Compute accuracy percentages
I calculated all required percentages, including:

    * Percentage of correct matches
    * Percentage of correctly classified dogs
    * Percentage of correctly classified dog breeds
    * Percentage of correctly classified non-dogs

- Store the statistics
I created a results statistics dictionary (results_stats) and added all numeric counts and percentage values.



## What I learned

- How to compute performance metrics from a structured results dictionary
- The difference between:

    * dog vs. non-dog classification accuracy
    * breed classification accuracy

- How statistical measurement helps evaluate machine learning model performance
- How to transform raw classification outputs into meaningful metrics



## Files used in this exercise

- calculates_results_stats.py – main implementation file
- calculates_results_stats_hints.py – includes hints, pseudocode, and guidance



## Summary

In this workspace, I calculated all required summary statistics to evaluate model performance. These statistics are essential for comparing different model architectures throughout the rest of the project.