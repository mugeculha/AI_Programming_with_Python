# Excercise files: 

Open the below files to continue with this excercise: 

- [check_images.py](../data/check_images.py)

- [check_images.txt](../data/check_images.txt)



## Purpose of This Workspace

The purpose of this workspace is to evaluate how well the image classification model performs on user-uploaded images, especially when these images are outside the main dog-breed dataset.
In this step, we check whether:

    * Dog images are classified with the correct breed
    * Flipped or altered versions of the same dog image produce consistent results
    * Non-dog animals are correctly identified as not dogs
    * Objects are not mistakenly classified as dogs

This provides an understanding of the model’s generalization ability and helps validate the correctness of the implemented classifier before progressing to final evaluation.



## What I Implemented

In this workspace, I performed the following:

- Prepared and uploaded four custom images into the uploaded_images directory:

    * A dog image (Dog_01.jpg)
    * A flipped/altered version of the same dog (Dog_02.jpg)
    * A non-dog animal (e.g., Panda_01.jpg)
    * A non-animal object (e.g., Coffee_Mug_01.jpg)

- Used the check_images.py script to:

    * Extract real labels from filenames
    * Classify each uploaded image using the selected model
    * Compare predicted labels with real labels
    * Determine if each classification is a match

- Saved and reviewed results inside check_images.txt.
- Analyzed the classification accuracy and consistency of the model across different image types.



## What I Learned

Through this exercise, I learned:

- How to verify classifier performance on custom images
- How the model behaves with:

    * Normal dog images
    * Mirrored/different-angle versions of the same dog
    * Non-dog animals
    * Household objects

- How to interpret the classifier output in terms of:

    * True label
    * Predicted label
    * Match/Mismatch result

- How model sensitivity can affect the classification of flipped or unusual images
- How to evaluate model reliability for real-world usage

This step improved my understanding of model robustness and error behavior.



## Files Used in This Exercise

- check_images.py
This script processes each uploaded image and performs the following:

    * Reads the image filename and extracts the true label
    * Classifies the image using the CNN model
    * Compares the predicted label with the real label
    * Prints and saves results into the output text file

It is the main execution file for this workspace.

- check_images.txt
This file contains the generated results, including:

    * Filename
    * Real label (from filename)
    * Classifier label
    * Whether the prediction is a match

It serves as the evaluation record used to answer the questions required for this task.



## Summary

This workspace allowed me to test the classifier on realistic uploaded images and observe how accurately the model generalizes beyond the training set.
I uploaded four images, ran the classification script, analyzed the outputs, and identified where the model succeeded or struggled.
This step is an important validation stage before final project evaluation and demonstrates the model’s capability in practical scenarios.