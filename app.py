
from flask import Flask, request, jsonify
import scientific, conversions, currency

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Universal Calculator API",
        "endpoints": {
            "scientific": "/scientific?op=<operation>&value=<number>",
            "length": "/length?value=<number>&from=<unit>&to=<unit>",
            "currency": "/currency?amount=<number>&from=<currency>&to=<currency>",
            "temperature": "/temperature?value=<number>&from=<unit>&to=<unit>"
        },
        "examples": {
            "scientific": "/scientific?op=sin&value=1.57",
            "length": "/length?value=100&from=m&to=ft",
            "currency": "/currency?amount=100&from=USD&to=EUR",
            "temperature": "/temperature?value=100&from=C&to=F"
        }
    })

@app.route("/scientific")
def sci():
    try:
        op = request.args["op"]
        value = request.args["value"]
        result = scientific.calculate(op, value)
        if isinstance(result, str) and (result.startswith("Invalid") or "requires" in result):
             return jsonify(error=result), 400
        return jsonify(result=result)
    except KeyError as e:
        return jsonify(error=f"Missing parameter: {str(e)}"), 400
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.route("/length")
def length():
    try:
        value = float(request.args["value"])
        from_u = request.args["from"]
        to_u = request.args["to"]
        result = conversions.length(value, from_u, to_u)
        if isinstance(result, str) and result.startswith("Invalid"):
            return jsonify(error=result), 400
        return jsonify(result=result)
    except KeyError as e:
        return jsonify(error=f"Missing parameter: {str(e)}"), 400
    except ValueError:
        return jsonify(error="Invalid value: must be a number"), 400
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.route("/currency")
def curr():
    try:
        amount = float(request.args["amount"])
        from_cur = request.args["from"]
        to_cur = request.args["to"]
        result = currency.convert(amount, from_cur, to_cur)
        if isinstance(result, str) and (result.startswith("Invalid") or result.startswith("API error")):
             return jsonify(error=result), 400 if result.startswith("Invalid") else 500
        return jsonify(result=result)
    except KeyError as e:
        return jsonify(error=f"Missing parameter: {str(e)}"), 400
    except ValueError:
        return jsonify(error="Invalid amount: must be a number"), 400
    except Exception as e:
        return jsonify(error=str(e)), 500

@app.route("/temperature")
def temp():
    try:
        value = float(request.args["value"])
        from_u = request.args["from"]
        to_u = request.args["to"]
        result = conversions.temperature(value, from_u, to_u)
        if isinstance(result, str) and result.startswith("Invalid"):
            return jsonify(error=result), 400
        return jsonify(result=result)
    except KeyError as e:
        return jsonify(error=f"Missing parameter: {str(e)}"), 400
    except ValueError:
        return jsonify(error="Invalid value: must be a number"), 400
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
