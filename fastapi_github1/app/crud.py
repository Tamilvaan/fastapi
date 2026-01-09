from sqlalchemy.orm import Session
from . import models, schemas

def create_repo(db: Session, repo_data: schemas.RepoCreate, stars: int, url: str):
    db_repo = models.Repository(owner=repo_data.owner, name=repo_data.name, stars=stars, url=url)
    db.add(db_repo)
    db.commit()
    db.refresh(db_repo)
    return db_repo

def get_repo(db: Session, repo_id: int):
    return db.query(models.Repository).filter(models.Repository.id == repo_id).first()

def update_repo(db: Session, repo_id: int, repo_update: schemas.RepoUpdate):
    repo = db.query(models.Repository).filter(models.Repository.id == repo_id).first()
    if repo_update.stars is not None:
        repo.stars = repo_update.stars
    if repo_update.url is not None:
        repo.url = repo_update.url
    db.commit()
    db.refresh(repo)
    return repo

def delete_repo(db: Session, repo_id: int):
    repo = db.query(models.Repository).filter(models.Repository.id == repo_id).first()
    if repo:
        db.delete(repo)
        db.commit()
    return repo
