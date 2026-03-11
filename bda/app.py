from flask import Flask, render_template, request, jsonify
from blockchain import Blockchain

app = Flask(__name__)

blockchain = Blockchain()


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/add_product', methods=['GET','POST'])
def add_product():

    if request.method == "POST":

        product_id = request.form['product_id']
        actor = request.form['actor']
        action = request.form['action']
        location = request.form['location']

        blockchain.add_transaction(product_id, actor, action, location)

        previous_block = blockchain.last_block
        proof = blockchain.proof_of_work(previous_block['proof'])
        previous_hash = blockchain.hash(previous_block)

        block = blockchain.create_block(proof, previous_hash)

        return jsonify({
            "message":"Transaction added",
            "block":block
        })

    return render_template("add_product.html")


@app.route('/chain')
def full_chain():
    return jsonify({
        "chain": blockchain.chain,
        "length": len(blockchain.chain)
    })


@app.route('/track/<product_id>')
def track(product_id):

    history = []

    for block in blockchain.chain:
        for tx in block['transactions']:
            if tx['product_id'] == product_id:
                history.append(tx)

    return jsonify(history)

@app.route('/blockchain')
def blockchain_view():
    chain = blockchain.chain
    return render_template("blockchain.html", chain=chain)


if __name__ == '__main__':
    app.run(debug=True)