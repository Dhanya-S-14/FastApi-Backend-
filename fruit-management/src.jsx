
import { useState } from "react";
import "./App.css";

function App() {
  const [fruits, setFruits] = useState([
    { id: 1, name: "Apple", price: 100 },
    { id: 2, name: "Banana", price: 50 },
    { id: 3, name: "Mango", price: 120 },
  ]);

  const [name, setName] = useState("");
  const [price, setPrice] = useState("");
  const [editId, setEditId] = useState(null);

  // Add and Update
  const handleSubmit = (e) => {
    e.preventDefault();

    if (!name.trim() || !price || Number(price) <= 0) {
      alert("Enter valid fruit details");
      return;
    }

    if (editId !== null) {
      setFruits(
        fruits.map((fruit) =>
          fruit.id === editId
            ? { ...fruit, name, price: Number(price) }
            : fruit
        )
      );
      setEditId(null);
    } else {
      const newFruit = {
        id: Date.now(),
        name,
        price: Number(price),
      };

      setFruits([...fruits, newFruit]);
    }

    setName("");
    setPrice("");
  };

  // Edit
  const handleEdit = (fruit) => {
    setName(fruit.name);
    setPrice(String(fruit.price));
    setEditId(fruit.id);
  };

  // Delete
  const handleDelete = (id) => {
    setFruits(fruits.filter((fruit) => fruit.id !== id));
  };

  // Cancel Update
  const handleCancel = () => {
    setName("");
    setPrice("");
    setEditId(null);
  };

  return (
    <div className="app">
      <header>
        <h1>🍎 Fruit Management</h1>
        <p>Manage your fruit inventory</p>
      </header>

      <div className="container">
        <form onSubmit={handleSubmit}>
          <h2>{editId !== null ? "Update Fruit" : "Add Fruit"}</h2>

          <input
            type="text"
            placeholder="Fruit Name"
            value={name}
            onChange={(e) => setName(e.target.value)}
          />

          <input
            type="number"
            placeholder="Fruit Price"
            min="0.01"
            step="0.01"
            value={price}
            onChange={(e) => setPrice(e.target.value)}
          />

          <button type="submit">
            {editId !== null ? "Update Fruit" : "Add Fruit"}
          </button>

          {editId !== null && (
            <button type="button" onClick={handleCancel} className="cancel">
              Cancel
            </button>
          )}
        </form>

        <div className="fruit-list">
          <h2>Fruit List ({fruits.length})</h2>

          {fruits.length === 0 ? (
            <p>No fruits available</p>
          ) : (
            fruits.map((fruit) => (
              <div className="fruit-item" key={fruit.id}>
                <div>
                  <h3>{fruit.name}</h3>
                  <p>₹{fruit.price}</p>
                </div>

                <div className="actions">
                  <button onClick={() => handleEdit(fruit)}>
                    Edit
                  </button>

                  <button
                    className="delete"
                    onClick={() => handleDelete(fruit.id)}
                  >
                    Delete
                  </button>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
