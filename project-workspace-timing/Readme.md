# Excercise files: 

Open the below files to continue with this excercise: 

- [check_images.py](../data/check_images.py)



# Purpose of This Workspace

The purpose of the Timing Workspace is to measure how long the image classification program takes to run using different CNN model architectures (e.g., alexnet, vgg, resnet).
This workspace helps you understand:

    * How to track the execution time of a Python program
    * How the choice of CNN model affects total runtime
    * How to implement performance measurement in a real-world ML workflow

By the end of this exercise, you will know how to compute processing duration, present the time in a human-readable format, and compare model efficiency based on run time.



# What I Implemented

Within this workspace, I implemented the logic necessary to:

- Measure Execution Time

    * Capture the program’s start time using time.time()
    * Capture the end time once all processing steps are completed
    * Compute the total runtime by subtracting the two values

- Convert Seconds into a Readable Format

I converted the raw processing time (in seconds) into:

    * Hours (hh)
    * Minutes (mm)
    * Seconds (ss)

This makes the output easier to understand and present in reports.

- Print a Clear Timing Summary

At the end of the program, I printed a formatted summary such as:

Total Elapsed Runtime: 0:02:31

This aligns with typical machine learning workflow reporting standards.



# What I Learned

During this workspace, I gained a deeper understanding of:

- Measuring Program Performance

    * How to accurately measure execution time using Python’s time module.
    * Why timing is important when comparing multiple models.

- Efficiency Differences Between CNN Models

    * Some architectures (like resnet) process faster than others (like vgg).
    * Timing helps identify which model is appropriate for large datasets or limited runtime environments.

- Integrating Timing Code Into a Larger Project

    * Clean placement of timing statements
    * Ensuring timing calculations occur before and after the entire pipeline
    * How timing complements other project components (classification, label checking, statistics)



# Files Used in This Exercise

- check_images.py

This is the primary script for this workspace.
It contains the timing implementation and serves as the main executable for running:

    * Argument parsing
    * Label extraction
    * Image classification
    * Calculating statistics
    * Printing results
    * Measuring total execution time

The timing code is embedded at the start and end of this file using:

start_time = time.time()
end_time = time.time()
total_time = end_time - start_time

No hints file is provided for this workspace.



# Summary

In the Timing Workspace, I implemented and learned how to:

    * Measure the total runtime of a Python program
    * Convert raw seconds into a structured format (hh:mm:ss)
    * Compare model performance using timing data
    * Integrate timing logic into a larger ML pipeline

This step completes the performance analysis part of the project, allowing me to understand not only what the models predict but also how efficiently they operate.