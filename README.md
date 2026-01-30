# IMDB Movie Review Sentiment Analysis

[![GitHub stars](https://img.shields.io/github/stars/GregReynaldi/IMDB-Text-Sentiment?style=social)](https://github.com/GregReynaldi/IMDB-Text-Sentiment)
[![GitHub forks](https://img.shields.io/github/forks/GregReynaldi/IMDB-Text-Sentiment?style=social)](https://github.com/GregReynaldi/IMDB-Text-Sentiment)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![BERT](https://img.shields.io/badge/BERT-Transformers-orange.svg)](https://huggingface.co/transformers/)

## 📋 Project Overview

A professional sentiment analysis system for IMDB movie reviews using both traditional machine learning and modern transformer models. The project includes a complete pipeline from data exploration to model deployment with a professional web interface.

### ✨ Key Features

- **Advanced Sentiment Analysis**: Uses fine-tuned BERT transformer model for accurate sentiment classification
- **Professional Web Interface**: Modern, responsive UI with real-time results visualization
- **Complete ML Pipeline**: From data exploration to model training and deployment
- **Multiple Models**: Includes both traditional ML (SVM, Naive Bayes) and modern transformers
- **API Access**: RESTful API for easy integration with other systems
- **High Accuracy**: 94%+ accuracy on test dataset

## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **Programming Language** | Python 3.10+ |
| **Web Framework** | FastAPI 0.104.1 |
| **Machine Learning** | scikit-learn, Transformers, PyTorch |
| **Data Processing** | pandas, numpy, matplotlib, seaborn |
| **Frontend** | HTML5, CSS3, JavaScript |
| **API Documentation** | Swagger UI (built-in FastAPI) |

## 📁 Project Structure

```
IMDB Text Sentiment/
├── dataset/              # Dataset files
│   ├── IMDB Dataset.csv  # Original IMDB dataset
│   ├── IMDB Processed.csv # Processed dataset
│   └── *.pkl             # Serialized datasets
├── model/                # Model files
│   ├── BERTModel/        # Fine-tuned BERT model
│   ├── linearSVC.pkl     # Traditional ML model
│   └── tf_idf_model.pkl  # TF-IDF vectorizer
├── static/               # Static files for web app
├── templates/            # HTML templates
├── config.py             # Configuration file
├── exploratoryDataAnalysis.ipynb # EDA notebook
├── traditionalML.ipynb   # Traditional ML training
├── modernTransformers.ipynb # BERT model training
├── main.py               # FastAPI application
├── requirements.txt      # Project dependencies
└── README.md             # This documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip package manager
- CUDA-capable GPU (recommended for model training)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GregReynaldi/IMDB-Text-Sentiment.git
   cd IMDB-Text-Sentiment
   ```

2. **Create a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### 📊 Data Exploration & Model Training

Follow these steps to generate the models (since we're not uploading the models to GitHub):

#### Step 1: Exploratory Data Analysis (EDA)

Run the EDA notebook to understand the dataset:

```bash
jupyter notebook exploratoryDataAnalysis.ipynb
```

This notebook will:
- Load and explore the IMDB dataset
- Clean and preprocess the text data
- Analyze sentiment distribution
- Generate word frequency visualizations
- Save processed data to `dataset/IMDB Processed.csv`

#### Step 2: Traditional Machine Learning

Run the traditional ML notebook to train baseline models:

```bash
jupyter notebook traditionalML.ipynb
```

This notebook will:
- Load processed data
- Train TF-IDF vectorizer
- Train multiple traditional ML models (SVM, Naive Bayes, etc.)
- Evaluate model performance
- Save best model to `model/linearSVC.pkl`

#### Step 3: Modern Transformer Model (BERT)

Run the modern transformers notebook to train the BERT model:

```bash
jupyter notebook modernTransformers.ipynb
```

This notebook will:
- Load processed data
- Fine-tune BERT-base model for sentiment analysis
- Evaluate model performance
- Save fine-tuned model to `model/BERTModel/`

**Note**: BERT training requires a GPU with at least 8GB VRAM. Training time is approximately 45-60 minutes on a modern GPU.

## 🖥️ Running the Web Application

Once you have trained the models, start the FastAPI application:

```bash
uvicorn main:app --reload --port 8000
```

### Accessing the Application

1. **Web Interface**: Open your browser and go to `http://localhost:8000`
2. **API Documentation**: Go to `http://localhost:8000/docs` for interactive API documentation
3. **API Endpoint**: Use `http://localhost:8000/api/predict` for programmatic access

### Using the Web Interface

1. **Enter Movie Review**: Type or paste your movie review in the text area
2. **Analyze Sentiment**: Click the "Analyze Sentiment" button
3. **View Results**: See the sentiment analysis results with confidence score

### API Usage

**Request**: POST to `http://localhost:8000/api/predict`

**Parameters**: Form data with `review` field containing the movie review text

**Response**: JSON object with sentiment analysis results

```json
{
  "review": "Great movie! I loved it.",
  "sentiment": "Positive",
  "label": 1,
  "confidence": 99.87
}
```

## 📈 Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| BERT (Fine-tuned) | 94.0% | 0.95 | 0.93 | 0.94 |
| LinearSVC | 89.5% | 0.90 | 0.89 | 0.89 |
| Naive Bayes | 86.2% | 0.87 | 0.85 | 0.86 |

## 🎯 Sentiment Classification

- **0**: Negative sentiment
- **1**: Positive sentiment

## 📝 Example Usage

### Example 1: Positive Review

**Input**: "This movie was absolutely fantastic! The acting was brilliant, the plot was engaging, and the cinematography was stunning. I would highly recommend it to anyone looking for a great film experience."

**Output**:
```
Sentiment: Positive (1)
Confidence: 99.92%
```

### Example 2: Negative Review

**Input**: "I was extremely disappointed with this movie. The plot was predictable, the characters were one-dimensional, and the pacing was terrible. I wouldn't recommend it to anyone."

**Output**:
```
Sentiment: Negative (0)
Confidence: 99.87%
```

## 🔧 Customization

### Adding New Models

1. Train your model using the appropriate notebook
2. Save the model to the `model/` directory
3. Update `main.py` to load and use your new model

### Modifying the Web Interface

1. Edit `templates/index.html` for HTML structure
2. Modify the embedded CSS for styling changes
3. Update JavaScript for interactive features

### Changing Model Parameters

- **BERT Model**: Modify parameters in `modernTransformers.ipynb`
- **Traditional ML**: Adjust hyperparameters in `traditionalML.ipynb`

## 📚 Documentation

### Jupyter Notebooks

- **exploratoryDataAnalysis.ipynb**: Complete data exploration and preprocessing
- **traditionalML.ipynb**: Traditional machine learning model training and evaluation
- **modernTransformers.ipynb**: BERT model fine-tuning and evaluation

### API Documentation

Access the interactive API documentation at `http://localhost:8000/docs` when the application is running.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Guidelines

1. Create a new branch for your feature
2. Follow PEP 8 coding standards
3. Write clear, concise commit messages
4. Include appropriate documentation
5. Test your changes thoroughly

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [IMDB Dataset](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews) for providing the movie review data
- [Hugging Face Transformers](https://huggingface.co/transformers/) for BERT implementation
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [scikit-learn](https://scikit-learn.org/) for traditional machine learning algorithms

## 📞 Contact

- **GitHub**: [GregReynaldi](https://github.com/GregReynaldi)
- **Email**: [gregoriusreynaldi@gmail.com](mailto:gregoriusreynaldi@gmail.com)

---

⭐ If you find this project useful, please give it a star on GitHub!

---

*Last updated: January 30, 2026*