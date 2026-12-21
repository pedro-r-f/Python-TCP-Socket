# Python-TCP-Socket
A simple client-server application built with Python using TCP sockets. This project explores the fundamentals of network communication, allowing a client to connect to a server and exchange messages.

## Features

TCP client-server communication.

Connection between client and server using IP address and port.

Message transmission between client and server.

Basic connection handling.

## Technologies

Python 3

Socket Programming

TCP/IP

## Project Structure

tcp-socket/
-> client.py
-> server.py
-> README.md

## How It Works

The application follows a client-server architecture:

The server creates a TCP socket and binds it to a specific IP address and port.

The server listens for incoming connections.

The client creates a socket and connects to the server.

After establishing the connection, both sides can exchange messages.

## Getting Started

Requirements

Python 3.x

## Running the Server

Open a terminal and execute:

python server.py

Running the Client

Open another terminal and execute:

python client.py

Make sure the server is running before starting the client.

## Learning Objectives

This project was developed to practice fundamental networking concepts, including:

TCP communication.

Client-server architecture.

Socket creation and configuration.

Connection establishment.

Sending and receiving data.

Future Improvements

Support multiple simultaneous clients.

Implement a continuous messaging system.

Add connection error handling.

Implement a chat system with multiple users.
