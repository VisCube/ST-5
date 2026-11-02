#!/usr/bin/env python3

import connexion

from openapi_server import encoder


def main():
    app = connexion.App(__name__, specification_dir='./openapi/')
    app.app.json = encoder.JSONEncoder(app.app)
    app.add_api('openapi.yaml',
                arguments={'title': 'API списка задач'},
                pythonic_params=True)

    app.run(port=8080)


if __name__ == '__main__':
    main()
