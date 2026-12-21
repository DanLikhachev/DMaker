from flask import Flask, render_template, request, redirect, url_for, abort, jsonify
from datetime import datetime

from models import db, Subject, Company, Part, Document
from data_da import get_dadata


app = Flask(__name__)

app.template_folder = 'pages'

if __name__ == '__main__':
    app.run(debug=True)
