from django.db import models
class Stack(models.Model):
  stack_name=models.CharField(max_length=100)


  def __str__(self)->str:
    return self.stack_name



class Project(models.Model):
  project_name=models.CharField(max_length=100)
  project_description=models.TextField()
  project_url=models.URLField(max_length=200, unique=True)
  project_stack=models.ManyToManyField(Stack)


  def __str__(self)->str:
    return self.project_name


