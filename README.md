# Mini-RAG 
------------------ project dsc



## Requirments 
1- Install `Python` using MiniConda. <br>
2- Create separated enviroment.
```bash
conda create -n [your_env_name] python=3.8
```
3-Activate the enviroment created .
```bash
$ conda activate [your_env_name]
```

## Installation
1- Install required packages.
```bash
$ pip install -r requirements.txt
```
2- setup Enviroment variables.
```bash 
$ cp .env.example .env
```



3- Run Docker Compose Services

```bash
$ cd docker
$ cp .env.example .env
```

- update `.env` with your credentials



```bash
$ cd docker
$ sudo docker compose up -d
```


4- Run FastAPI server
```bash 
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```




## POSTMAN Collection

Download the Postman collection from [assets/mini-rag-app.postman_collection.json](./assets/mini-rag-app.postman_collection.json)