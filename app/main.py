import socket  # noqa: F401


class Http_1_1_Response:

    HTTP_VERSION = "HTTP/1.1"

    status_line = headers = response_body = None

    def __init__(self):
        print("new Http_1_1_ServerResponse object intialized")


    def setStatusLine(self, code):

        self.status_line = self.HTTP_VERSION

        if code == 200:
            self.status_line += " 200 OK"

        elif code == 400:
            self.status_line += " 400 Bad Request"


    def get200OkEmptyRespone(self):
        return bytes("HTTP/1.1 200 OK\r\n\r\n", 'utf-8')


    def getResponseObject(self, status_code=400):

        self.setStatusLine(status_code)
        resp = self.status_line + "\r\n" + self.headers + "\r\n" + self.response_body

        return bytes(resp, 'utf-8')


def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # TODO: Uncomment the code below to pass the first stage
    #

    '''
    main()
        socket_handler -> create, connect, recieve and send
        process_handler -> main functionality to handle the comming requests from socket and send back response over the socket
        request_handler -> take recv() data from socket and extract all the information for process_handler
        response_handler -> just create a http standard response object to be consumed by socket_handler to sendall() back to client
    '''
    # server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    # with socket.create_server(("localhost", 4221), reuse_port=True) as socket_obj:
    with socket.create_server(("localhost", 4221)) as socket_obj:
        # print(socket_obj)
        socket_obj.listen()
        conn, addr = socket_obj.accept() # wait for client

        print(conn)
        # print(addr)

        print("socket gethostname = ", socket.gethostname())
        print("socket getblocking = ", socket_obj.getblocking())
        print("socket getsockname = ", socket_obj.getsockname())
        # print("socket getpeername = ", socket_obj.getpeername())

        data = conn.recv(1024)
        # print(data)

        # process request and data
        print(f"Received Request: {data.decode()}")

        # handle functionality w.r.t. request

        # create response object
        resp_obj = Http_1_1_Response()

        # send response object via socket
        conn.sendall(resp_obj.get200OkEmptyRespone())


if __name__ == "__main__":
    main()
