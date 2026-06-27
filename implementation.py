import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class LeveragedTradingModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(LeveragedTradingModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        x = self.sigmoid(x)
        return x

def simulate_leveraged_trade(initial_collateral, leverage_ratio, price_change):
    """
    Simulates the lifecycle of a leveraged trade.
    Args:
        initial_collateral (float): Initial collateral in the trade.
        leverage_ratio (float): Leverage ratio (e.g., 2x, 3x).
        price_change (float): Percentage change in the asset price (-1 to 1).

    Returns:
        float: Final collateral after price change and liquidation check.
    """
    position_value = initial_collateral * leverage_ratio
    new_position_value = position_value * (1 + price_change)
    new_collateral = new_position_value / leverage_ratio

    # Liquidation check: if collateral drops below a threshold (e.g., 50% of initial)
    liquidation_threshold = 0.5 * initial_collateral
    if new_collateral < liquidation_threshold:
        return 0.0  # Liquidated
    return new_collateral

if __name__ == '__main__':
    # Dummy data for testing
    input_dim = 3  # Example: [initial_collateral, leverage_ratio, price_change]
    hidden_dim = 5
    output_dim = 1  # Output: final collateral after trade

    # Initialize the model
    model = LeveragedTradingModel(input_dim, hidden_dim, output_dim)

    # Example data: [initial_collateral, leverage_ratio, price_change]
    dummy_data = np.array([[100.0, 2.0, 0.1], [100.0, 3.0, -0.2], [100.0, 5.0, -0.5]])
    dummy_data_tensor = torch.tensor(dummy_data, dtype=torch.float32)

    # Simulate leveraged trades
    for trade in dummy_data:
        initial_collateral, leverage_ratio, price_change = trade
        final_collateral = simulate_leveraged_trade(initial_collateral, leverage_ratio, price_change)
        print(f"Initial Collateral: {initial_collateral}, Leverage Ratio: {leverage_ratio}, "
              f"Price Change: {price_change}, Final Collateral: {final_collateral}")

    # Forward pass through the model
    output = model(dummy_data_tensor)
    print("Model Output:", output.detach().numpy())