# Excercise files: 

Open the below files to continue with this excercise: 

- [get_input_args.py](../data/get_input_args.py)



## Purpose of This Workspace

The purpose of this workspace is to implement command-line argument handling for the project using the get_input_args.py script.
This module allows the user to specify key inputs when running the pet image classification program, such as:

    * The directory containing pet images
    * The CNN model architecture to use
    * The file containing valid dog breed names

Implementing command-line arguments makes the overall program flexible, reusable, and suitable for automation and testing.



## What I Implemented

In this exercise, I completed and validated the get_input_args.py file by:

- Importing the argparse library
Used Python’s built-in argparse module to create a standardized interface for reading user inputs.

- Defining command-line inputs
Implemented three required/program-relevant arguments:

    * --dir: Path to the pet images directory
    * --arch: CNN model architecture (e.g., resnet, alexnet, vgg)
    * --dogfile: Text file containing dog breed names

- Adding descriptions and help messages
Provided clear explanations for each argument so that users understand how to use them properly.

- Returning parsed arguments
Ensured that the function returns a structured ArgumentParser object containing user-provided values.

- Validating behavior
Tested the arguments using example terminal commands such as:

python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt

This implementation ensures that the overall program can be configured dynamically without modifying the source code.



## What I Learned

Through this workspace, I developed a deeper understanding of:

    * How command-line arguments are handled in Python using argparse
    * How to write user-friendly CLI interfaces
    * How modular design improves reusability and flexibility in larger projects
    * How argument parsing integrates with the classification pipeline
    * How default values, choices, and help messages contribute to consistent program execution

This step also demonstrated how professional machine learning codebases allow flexible experimentation with model architectures.



## Files Used in This Exercise

- get_input_args.py

This file is responsible for parsing user inputs provided via the command line. It defines the program interface and ensures that all necessary arguments are available before the rest of the pipeline executes.

The key arguments implemented in the script:

    * --dir: Directory path containing images
    * --arch: CNN model to use
    * --dogfile: Dog names file to load

This script is essential for enabling flexible execution of the entire project.



## Summary

In the project-workspace-command-line-arguments environment, I implemented command-line input handling using Python’s argparse library. I defined arguments for the image directory, model architecture, and dog breed list file. This step adds flexibility, scalability, and user control to the full pet image classification pipeline.
The resulting script enables the program to be executed from the terminal with different configurations, supporting future testing and model comparison.