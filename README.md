# The Decorator Paradox

**Theme:** Python Decorators

## Description
A Flask API project demonstrating how decorator order and implementation can cause bugs, especially when combining logging and authentication decorators.

## Bugs
- Logging and authentication decorators interfere with each other.
- Changing decorator order changes endpoint behavior.
- Some endpoints may skip logging or authentication unexpectedly.

## Endpoints
- `/public`: No auth, logs request.
- `/private`: Requires auth, logs request. Decorator order may cause auth to be skipped.
- `/paradox`: Logging and auth order swapped, causing different bugs.

## Installation
```bash
pip install -r requirements.txt
```

## How to Run
```bash
python app/main.py
```

## Try It
- Access `/public` (should always work)
- Access `/private` with and without header `Authorization: secret-token`
- Access `/paradox` with and without header `Authorization: secret-token`
- Observe logs and responses for paradoxical behavior.

## How to Fix the Bugs
1. **Use `functools.wraps` in your decorators** to preserve function metadata and avoid issues with Flask routing and decorator stacking:
   ```python
   import functools
   def log_request(func):
	   @functools.wraps(func)
	   def wrapper(*args, **kwargs):
		   print(f"Logging: {request.method} {request.path}")
		   return func(*args, **kwargs)
	   return wrapper
   ```
2. **Be mindful of decorator order**: Place authentication before logging if you want to avoid logging unauthorized requests.
3. **Test endpoints with different decorator orders** to observe and fix unexpected behaviors.