# Benchmarking Multimodal Large Language Models for Scientific Visualization Literacy

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![arXiv](https://img.shields.io/badge/arXiv-2607.15176v1-b31b1b.svg)](https://arxiv.org/pdf/2607.15176v1)
[![GitHub Stars](https://img.shields.io/github/stars/patdmp/mllm-scivis-lit-benchmark)](https://github.com/patdmp/mllm-scivis-lit-benchmark/stargazers)
[![GitHub Issues](https://img.shields.io/github/issues/patdmp/mllm-scivis-lit-benchmark)](https://github.com/patdmp/mllm-scivis-lit-benchmark/issues)

---

## Overview

This repository provides an implementation of the paper **[Benchmarking Multimodal Large Language Models for Scientific Visualization Literacy](https://arxiv.org/pdf/2607.15176v1)** by Patrick Phuoc Do, Chau M. Ta, and Chaoli Wang. The paper introduces a benchmark for evaluating the scientific visualization (SciVis) literacy of multimodal large language models (MLLMs). 

### Key Contributions:
1. **SciVis Literacy Benchmark**: A standardized assessment comprising 49 items based on 18 scientific visualizations and illustrations, spanning 8 visualization techniques and 11 task types.
2. **Model Evaluation**: Six MLLMs (three closed-source and three open-source) were benchmarked under a closed-world protocol, compared against data from 485 human participants.
3. **Findings**: 
   - Gemini outperformed other models and exceeded the human mean in evaluated subsets.
   - Open-source models lagged behind the human baseline.
   - Performance varied significantly across visualization techniques and task types.
4. **Error Analysis**: Identified recurring challenges in quantitative estimation, flow-direction interpretation, and grounded encoding interpretation.

This repository contains the Python implementation (`implementation.py`) to replicate the benchmarking experiments, along with the datasets and evaluation metrics used in the paper.

---

## How It Works

The implementation follows the methodology outlined in the paper to benchmark MLLMs on scientific visualization literacy. Here's a breakdown of the workflow:

### 1. **Dataset Preparation**
   - The benchmark dataset includes 49 assessment items derived from 18 scientific visualizations and illustrations.
   - These visualizations span **8 visualization techniques** (e.g., isosurfaces, volume rendering, streamlines) and **11 task types** (e.g., search, spatial understanding, quantitative estimation).

### 2. **Model Evaluation**
   - Six MLLMs are evaluated: three closed-source models (e.g., Gemini) and three open-source models.
   - Models are tested under a **closed-world protocol**, where they are provided with controlled inputs and expected to generate outputs for specific questions.

### 3. **Performance Metrics**
   - Model performance is compared to human participants using metrics such as **accuracy** and **task-specific scores**.
   - Results are analyzed across different visualization techniques and task types to identify strengths and weaknesses.

### 4. **Error Analysis**
   - The script includes functionality to analyze common failure cases, such as:
     - Errors in quantitative estimation.
     - Misinterpretation of flow directions.
     - Challenges with grounded encoding interpretation.

---

## Getting Started

Follow these instructions to set up and run the benchmarking script.

### Prerequisites
- Python 3.8 or higher
- Required Python libraries (see `requirements.txt`)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/patdmp/mllm-scivis-lit-benchmark.git
   cd mllm-scivis-lit-benchmark
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

The main script, `implementation.py`, allows you to benchmark MLLMs on the SciVis literacy dataset and analyze their performance.

### Running the Script
1. **Benchmarking Models**:
   Run the script to benchmark a specific model:
   ```bash
   python implementation.py --model <model_name> --dataset <path_to_dataset>
   ```
   Replace `<model_name>` with the name of the model to evaluate (e.g., `Gemini`, `OpenSourceModel1`) and `<path_to_dataset>` with the path to the SciVis literacy dataset.

2. **Analyzing Results**:
   To analyze the results and generate performance metrics:
   ```bash
   python implementation.py --analyze --results <path_to_results>
   ```
   Replace `<path_to_results>` with the path to the output results file.

3. **Error Analysis**:
   To perform an error analysis on the model's outputs:
   ```bash
   python implementation.py --error-analysis --results <path_to_results>
   ```

### Example
To evaluate the Gemini model on the provided dataset:
```bash
python implementation.py --model Gemini --dataset ./data/scivis_literacy.json
```

To analyze the results:
```bash
python implementation.py --analyze --results ./results/gemini_results.json
```

---

## Repository Structure

```
mllm-scivis-lit-benchmark/
│
├── data/
│   ├── scivis_literacy.json       # Benchmark dataset
│   └── example_visualizations/    # Example visualizations used in the benchmark
│
├── results/
│   └── ...                        # Directory for storing model results
│
├── implementation.py              # Main script for benchmarking and analysis
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
└── LICENSE                        # License file
```

---

## Results

The results of the benchmarking experiments can be found in the [Results](results/) directory. Key findings include:
- **Gemini**: Outperformed other models and exceeded the human mean in evaluated subsets.
- **Open-Source Models**: Showed room for improvement, particularly in tasks involving quantitative estimation and flow-direction interpretation.

For a detailed breakdown of the results, see the [paper](https://arxiv.org/pdf/2607.15176v1).

---

## Contributing

We welcome contributions to improve the benchmark and expand its capabilities. To contribute:
1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Submit a pull request with a clear description of your changes.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Citation

If you use this benchmark or code in your research, please cite the original paper:

```
@article{do2023benchmarking,
  title={Benchmarking Multimodal Large Language Models for Scientific Visualization Literacy},
  author={Patrick Phuoc Do and Chau M. Ta and Chaoli Wang},
  journal={arXiv preprint arXiv:2607.15176v1},
  year={2023}
}
```

---

## Acknowledgments

We thank the authors of the paper for their valuable contributions to the field of multimodal AI and scientific visualization evaluation. Special thanks to the open-source community for their support in advancing AI research.