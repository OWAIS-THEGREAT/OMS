# Distributed Order Management System (OMS)

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-Backend-green?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/RabbitMQ-EventDriven-orange?style=for-the-badge&logo=rabbitmq" />
  <img src="https://img.shields.io/badge/PostgreSQL-Database-blue?style=for-the-badge&logo=postgresql" />
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker" />
  <img src="https://img.shields.io/badge/Microservices-Architecture-black?style=for-the-badge" />
</p>

## Overview

A scalable and fault-tolerant **Order Management System (OMS)** built using a **FastAPI microservices architecture** with asynchronous communication powered by RabbitMQ.

This project simulates a real-world distributed backend system handling:

* Order creation
* Inventory reservation
* Payment processing
* Compensation workflows
* Event-driven communication
* Retry handling and Dead Letter Queues (DLQ)
* Idempotent payment processing
* Distributed transaction orchestration

The architecture follows modern backend engineering principles inspired by production-grade e-commerce and logistics systems.

---

# Architecture

```text
                        +----------------+
                        |  API Gateway   |
                        +--------+-------+
                                 |
          -------------------------------------------------
          |                     |                         |
          v                     v                         v
+----------------+   +----------------+      +----------------+
|  Order Service |   | Inventory Svc  |      | Payment Service|
+--------+-------+   +--------+-------+      +--------+-------+
         |                        ^                     |
         |                        |                     |
         v                        |                     v
                +--------------------------------+
                |          RabbitMQ              |
                |  Event Bus / Async Messaging   |
                +--------------------------------+
                                 |
                                 v
                       +----------------+
                       | Dead Letter Q  |
                       +----------------+
```

---

# Core Features

## Event-Driven Architecture

Services communicate asynchronously through RabbitMQ events instead of direct synchronous coupling.

Example workflow:

```text
Order Created
    ↓
Inventory Reserved
    ↓
Payment Processed
    ↓
Order Confirmed
```

---

## Saga-Based Compensation Workflow

If payment fails after inventory reservation:

```text
Payment Failed
    ↓
Release Inventory
    ↓
Order Marked FAILED
```

This ensures consistency across distributed services.

---

## Idempotent Payment Processing

Implemented idempotency keys to prevent duplicate payment processing during retries or repeated event delivery.

---

## Dead Letter Queue (DLQ)

Failed messages are routed to DLQs after retry exhaustion for:

* Fault isolation
* Failure analysis
* Manual replay/recovery
* Reliable async processing

---

## Retry Handling

Transient failures are automatically retried before moving messages to DLQ.

---

## API Gateway

Centralized gateway handling:

* Request routing
* Service abstraction
* Authentication flow integration
* Unified API access

---

## Outbox Pattern

Implemented reliable event publishing using the Outbox Pattern to maintain consistency between database transactions and event delivery.

---

# Tech Stack

| Layer            | Technologies                       |
| ---------------- | ---------------------------------- |
| Backend          | FastAPI, Python                    |
| Messaging        | RabbitMQ                           |
| Database         | PostgreSQL                         |
| ORM              | SQLAlchemy                         |
| Containerization | Docker, Docker Compose             |
| Architecture     | Microservices, Event-Driven        |
| Reliability      | DLQ, Retry Mechanisms, Idempotency |
| Patterns         | Saga Pattern, Outbox Pattern       |

---

# Microservices

## Order Service

Responsible for:

* Order creation
* Order lifecycle management
* Publishing order events
* Compensation orchestration

---

## Inventory Service

Responsible for:

* Stock reservation
* Inventory release
* Concurrent-safe stock deduction
* Inventory validation

---

## Payment Service

Responsible for:

* Payment processing
* Idempotent transaction handling
* Payment success/failure events

---

# Distributed Workflow Example

```text
1. User creates order
2. Order Service publishes `order_created`
3. Inventory Service reserves stock
4. Inventory publishes `inventory_reserved`
5. Payment Service processes payment
6. Payment publishes success/failure event
7. Order Service updates final state
8. Compensation flow triggers if payment fails
```

---

# Reliability & Scalability Concepts

This project demonstrates:

* Asynchronous messaging
* Distributed transactions
* Event-driven architecture
* Service decoupling
* Fault tolerance
* Retry mechanisms
* Dead Letter Queues
* Idempotent operations
* Concurrent-safe inventory handling
* Scalable backend design

---

# Folder Structure

```text
services/
├── order-service/
├── inventory-service/
├── payment-service/
├── api-gateway/
```

---

# Running the Project

## Clone Repository

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

---

## Start Services

```bash
docker compose up --build
```

---

# Environment Variables

Example:

```env
SECRET_KEY=****
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# Future Improvements

* Distributed tracing
* Prometheus & Grafana monitoring
* Kubernetes deployment
* Circuit breakers
* Service discovery
* Rate limiting
* Event sourcing
* Distributed caching

---

# Resume Highlights

This project demonstrates practical experience with:

* Distributed systems
* Production-style backend architecture
* Async event processing
* Microservices communication
* Fault-tolerant workflows
* Scalable API design

---

# Author

**Mohammed Owais**

Backend Engineer | FastAPI | Distributed Systems | Microservices | Event-Driven Architecture

GitHub: [https://github.com/OWAIS-THEGREAT](https://github.com/OWAIS-THEGREAT)
LinkedIn: [https://linkedin.com](https://linkedin.com)
