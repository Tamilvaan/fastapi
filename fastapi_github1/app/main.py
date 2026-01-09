from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from app import models, schemas, crud, database, github_service

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="GitHub Repo API")

@app.post("/repos/", response_model=schemas.RepoResponse)
def create_repo(repo: schemas.RepoCreate, db: Session = Depends(database.get_db)):
    github_data = github_service.fetch_github_repo(repo.owner, repo.name)
    if not github_data:
        raise HTTPException(status_code=404, detail="GitHub repo not found")
    return crud.create_repo(db, repo, github_data["stars"], github_data["url"])

@app.get("/repos/{repo_id}", response_model=schemas.RepoResponse)
def read_repo(repo_id: int, db: Session = Depends(database.get_db)):
    db_repo = crud.get_repo(db, repo_id)
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repo not found")
    return db_repo

@app.put("/repos/{repo_id}", response_model=schemas.RepoResponse)
def update_repo(repo_id: int, repo_update: schemas.RepoUpdate, db: Session = Depends(database.get_db)):
    db_repo = crud.update_repo(db, repo_id, repo_update)
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repo not found")
    return db_repo

@app.delete("/repos/{repo_id}", response_model=schemas.RepoResponse)
def delete_repo(repo_id: int, db: Session = Depends(database.get_db)):
    db_repo = crud.delete_repo(db, repo_id)
    if not db_repo:
        raise HTTPException(status_code=404, detail="Repo not found")
    return db_repo
