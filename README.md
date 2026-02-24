## Setup

```
docker compose up -d --build
```

## Review the output

```
docker image ls
docker container ls -a
```

## Check the output of the Python App
```
docker logs myfriends
```

## Shutdown

```
docker compose down
rm -rf ./data
docker compose up --build
```

