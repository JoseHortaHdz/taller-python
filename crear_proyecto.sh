#!/bin/bash
mkdir -p $1/src
mkdir -p $1/tests
touch $1/README.md
echo Proyecto $1 creado con éxito.
touch $1/.gitignore 
echo gitignore creado con éxito.