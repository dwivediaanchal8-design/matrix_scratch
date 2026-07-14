# Linear Algebra & Matrix Operations Engine from Scratch

A high-performance, lightweight Python engine that implements multidimensional matrix operations from scratch using the pure Python standard library, backed by an automated verification pipeline utilizing NumPy.

This repository serves as a production-grade structural portfolio piece demonstrating object-oriented programming (OOP), algorithm complexity control, clean code decoupling, and low-level mathematical implementation without third-party mathematical wrappers.

---

## 🚀 Architectural Key Features

* **Pure Python Compute Core**: Multi-dimensional matrix calculations structured using data isolation concepts and pure Python list operations.
* **Operator Overloading Engine**: Custom implementation of native Python dunder/magic methods (`__add__`, `__matmul__`) enabling mathematical notation styling like standard data science packages (e.g., `A + B` and `A @ B`).
* **NumPy Validation Pipeline**: Automated continuous verification layer checking matrix metrics against NumPy's high-speed C-backend engine using exact element assertions (`np.array_equal`).
* **Modular Enterprise Layout**: Distinct separation of execution context split across core logic layers (`src/`), formatting utility layers (`utils/`), and checking suites (`tests/`).

---

## 🛠️ Project Directory Layout

```text
matrix_scratch_project/
│
├── src/
│   ├── __init__.py
│   ├── matrix.py          # Compute engine core (Class & Magic Method declarations)
│   └── utils.py           # Multi-line alignment and user feedback formatting engines
│
├── tests/
│   ├── __init__.py
│   └── test_matrix.py     # System automated testing suite backed by NumPy validation
│
├── main.py                # Direct execution entry point and orchestration lifecycle handler
└── README.md              # System architecture documentation
