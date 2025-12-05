# Excercise files: 

Open the below files to continue with this excercise: 

- [print_results.py](../data/print_results.py)

- [print_results_hints.py](../data/print_results_hints.py)



## Purpose of This Workspace

The purpose of this workspace is to implement the final presentation layer of the Pet Image Classification project.
In previous stages, you:

    * generated classification results,
    * adjusted results with “is-a-dog” flags,
    * calculated detailed statistics.

In this step, your task is to format and print these results clearly and professionally using the print_results.py module.

This workspace focuses on:

    * Displaying overall summary statistics
    * Printing misclassified dogs
    * Printing misclassified dog breeds
    * Ensuring the final output matches Udacity’s project requirements

This is the final step before combining all components into the complete application (check_images.py).



## What I Implemented

In this workspace, I implemented the function print_results() inside:

    * print_results.py (main script)
    * Supported by print_results_hints.py

The key tasks implemented:

- Printed Summary Statistics

The function prints:

    * Number of images
    * Number of dog images
    * Number of not-a-dog images
    * Correct dog classification percentage
    * Correct breed classification percentage
    * Correct “not a dog” percentage
    * Match percentage between labels and predictions

These statistics come from the dictionary created in calculates_results_stats.py.

- Printed Misclassified Dogs

If:

    * The classifier says dog,
    * The label is not dog OR 
    * The label is dog,
    * The classifier says not dog

→ Then the image is printed as misclassified dog / non-dog.

This section helps evaluate how well the model separates dogs from non-dogs.

- Printed Misclassified Dog Breeds

If:

    * Both label & classifier say dog
    * But the predicted breed ≠ actual breed

→ Then the image is printed as wrong dog breed classification.

This section evaluates the model’s performance at the breed level.

- Organized and Professional Output

The results are formatted cleanly with:

    * Clear section headers
    * Line spacing
    * Percent symbols with rounding
    * Consistent indentation

This ensures the printed results are readable and easy to interpret.

## What I Learned

From this exercise, I learned:

- How to Format Output for Readability

I practiced designing clean console output using spacing, headings, and conditional sections.

- How to Interpret Classification Statistics

I deepened my understanding of:

    * Dog vs non-dog classification accuracy
    * Breed-level classification accuracy
    * How to interpret match percentages

- How to Work With Result Dictionaries

I practiced extracting and presenting information from:

    * results_dic
    * results_stats_dic

and learned how to display each key-value pair in a meaningful way.

- How to Print Only When Needed

I implemented conditional printing:

    * Only print misclassified dogs if misclassifications exist
    * Only print misclassified breeds if they exist

This makes the script professional and efficient.

## Files Used in This Exercise

- print_results.py

The main script where I implemented:

    * Summary printing
    * Misclassification printing
    * Breed misclassification printing
    * Proper formatting

- print_results_hints.py

A detailed hints and scaffolding file provided by Udacity.
It explains the full structure of the print_results function and guides the student step-by-step on what to print, how to access dictionary values, and where to implement missing code.
Contains several TODO sections that the student must complete, such as:

    * Printing the number of non-dog images
    * Printing all percentage-based statistics
    * Detecting incorrectly classified dogs
    * Detecting incorrectly classified breeds

This file does not execute the final logic itself; instead, it acts as a framework explaining what the final implementation should do.



## Summary

This workspace completes the final component of the Pet Image Classification project by producing professional and readable output.

In this stage, I:

    * Printed all summary statistics
    * Displayed misclassified dogs
    * Displayed misclassified dog breeds
    * Produced clean and clear output formatting

This step ensures the final application (check_images.py) provides a fully understandable report to the user.
With this, the results of the image classification pipeline become complete and ready for project submission.