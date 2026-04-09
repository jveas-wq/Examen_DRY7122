import json
with open('/home/devasc/labs/devnet-src/parsing/myfile.json', 'r') as json_file:
    ourjson = json.load(json_file)
    print("El valor del token es: {}".format(ourjson['access_token']))
    print("El tiempo que queda antes de que caduque es: {} segundos".format(ourjson['expires_in']))
