from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def count_vowels():
    result = None
    text_input = ""

    if request.method == 'POST':
        text_input = request.form['text_input']
        vowels = "aeiouAEIOU"
        result = sum(1 for char in text_input if char in vowels)
    
    return render_template('index.html', result=result, text_input=text_input)

if __name__ == '__main__':
    app.run(debug=True)
