# Excercise files: 

Open the below files to continue with this excercise: 

- [check_images.py](../data/check_images.py)



## Purpose of This Workspace

The purpose of this workspace is to finalize the pet image classifier project by:
- Running the CNN models (VGG, AlexNet, and ResNet) on the dataset of pet images.
- Collecting and analyzing classification results.
- Comparing outputs from `check_images.py` with the batch processing script `run_models_batch.sh`.
- Creating a detailed, clear, and final summary of model performance for evaluation purposes.
- Understanding strengths, weaknesses, and misclassifications of each CNN model.

This workspace focuses on the **final evaluation, reporting, and documentation** of the project results.

---

## What I Implemented

In this workspace, I:
- Executed `check_images.py` for all three CNN models to classify images.
- Compiled results into a detailed **ASCII table** including:
   * Total number of images
   * Dog and not-a-dog images
   * Accuracy percentages for dog detection, non-dog detection, breed classification, and overall match
   * Misclassified images
- Compared results from `check_images.py` with `run_models_batch.sh` to validate outputs.
- Created a final summary report (`final_results.txt`) containing model performance, misclassified images, runtimes, and discussion of objectives.

---

## What I Learned

- How to run multiple CNN models on the same dataset and gather statistics.
- How to analyze dog vs. non-dog classification and breed accuracy metrics.
- How to identify and interpret misclassified images.
- How to validate outputs by comparing different scripts.
- How to create a clear, comprehensive report meeting project rubric criteria.

---

## Files Used in This Exercise

- [`check_images.py`](../data/check_images.py)
- [`classify_images.py`](../data/classify_images.py)
- [`run_models_batch.sh`](../data/run_models_batch.sh)
- [`pet_images/`](../data/pet_images/)
- [`final_results.txt`](./final_results.txt)
- [`alexnet_pet-images.txt`, `vgg_pet-images.txt`, `resnet_pet-images.txt`] – Model-specific output files

---

## Project Workflow and Checks

- **File verification**: Ensured all scripts and images were available.
- **Script execution**: Ran `check_images.py` for VGG, AlexNet, and ResNet.
- **Result collection**: Gathered statistics including:
   * %CorrectDogs, %CorrectNotDogs, %CorrectBreeds, %Match
   * Misclassified images
- **Result compilation**: Created ASCII table for comparison.
- **Validation**: Compared `check_images.py` outputs with `run_models_batch.sh` outputs.
- **Final reporting**: Generated `final_results.txt` with detailed statistics, runtimes, and analysis.

---

## Model Performance 

VGG:
- Total Images: 40
- Dog Images: 30
- Not-a-Dog Images: 10
- %Correct Dogs: 100%
- %Correct Not-Dogs: 100%
- %Correct Breeds: 93.33%
- %Match: 87.50%
- Misclassified Images: Beagle_01170.jpg, Great_pyrenees_05367.jpg

AlexNet:
- Total Images: 40
- Dog Images: 30
- Not-a-Dog Images: 10
- %Correct Dogs: 100%
- %Correct Not-Dogs: 100%
- %Correct Breeds: 80%
- %Match: 75%
- Misclassified Images: Beagle_01141.jpg, Beagle_01170.jpg, Boston_terrier_02285.jpg, Golden_retriever_05182.jpg, Golden_retriever_05257.jpg, Great_pyrenees_05367.jpg

ResNet:
- Total Images: 40
- Dog Images: 30
- Not-a-Dog Images: 10
- %Correct Dogs: 100%
- %Correct Not-Dogs: 90%
- %Correct Breeds: 90%
- %Match: 82.50%
- Misclassified Images: cat_01.jpg; Beagle_01170.jpg, Golden_retriever_05182.jpg, Great_pyrenees_05367.jpg


---

## Summary

- **Objective Achievement**:
  - Dog vs. non-dog identification: All models accurate (VGG & AlexNet 100%, ResNet 90% for not-dogs)
  - Breed classification: VGG highest (93.33%), ResNet (90%), AlexNet (80%)
- **Consistency**: `check_images.py` outputs matched `run_models_batch.sh` outputs
- **Misclassified Images**: Listed and analyzed for all models
- **Key Takeaways**:
  - VGG is the most reliable for breed classification
  - All models effective for dog detection
  - Final ASCII table and report provide clear insights into model performance
- **Learning Outcome**: Demonstrates the importance of detailed evaluation, reproducibility, and clear reporting in CNN-based image classification projects.

