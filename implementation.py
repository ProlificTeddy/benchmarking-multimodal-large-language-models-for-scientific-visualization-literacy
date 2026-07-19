import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

class SimpleMLLM(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(SimpleMLLM, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return x

def generate_dummy_data(num_samples, input_dim, output_dim):
    X = np.random.rand(num_samples, input_dim).astype(np.float32)
    y = np.random.randint(0, output_dim, size=(num_samples,))
    return torch.tensor(X), torch.tensor(y)

def train_model(model, criterion, optimizer, train_data, train_labels, epochs=100):
    for epoch in range(epochs):
        optimizer.zero_grad()
        outputs = model(train_data)
        loss = criterion(outputs, train_labels)
        loss.backward()
        optimizer.step()
        if (epoch + 1) % 10 == 0:
            print(f"Epoch [{epoch + 1}/{epochs}], Loss: {loss.item():.4f}")

def evaluate_model(model, test_data, test_labels):
    with torch.no_grad():
        outputs = model(test_data)
        _, predicted = torch.max(outputs, 1)
        accuracy = (predicted == test_labels).sum().item() / test_labels.size(0)
        print(f"Accuracy: {accuracy * 100:.2f}%")

if __name__ == '__main__':
    # Hyperparameters
    input_dim = 10  # Number of features in the input
    hidden_dim = 32  # Number of hidden units
    output_dim = 5  # Number of classes
    num_samples = 500  # Number of samples for training/testing
    learning_rate = 0.01
    epochs = 50

    # Generate dummy data
    train_data, train_labels = generate_dummy_data(num_samples, input_dim, output_dim)
    test_data, test_labels = generate_dummy_data(int(num_samples * 0.2), input_dim, output_dim)

    # Initialize model, loss function, and optimizer
    model = SimpleMLLM(input_dim, hidden_dim, output_dim)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)

    # Train the model
    train_model(model, criterion, optimizer, train_data, train_labels, epochs)

    # Evaluate the model
    evaluate_model(model, test_data, test_labels)