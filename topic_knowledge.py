# topic_knowledge.py - Course Helper Chatbot Knowledge Base

knowledge_base = {
    # Object-Oriented Programming
    "what is oop": "OOP (Object-Oriented Programming) is a programming paradigm based on objects and classes. Key concepts include: Encapsulation, Inheritance, Polymorphism, and Abstraction. Example: A 'Car' class with properties like color, speed and methods like start(), stop().",
    "explain oop concepts": "OOP has 4 main pillars:\n1. Encapsulation: Bundling data and methods together\n2. Inheritance: Creating new classes from existing ones\n3. Polymorphism: Same interface, different implementations\n4. Abstraction: Hiding complex implementation details",
    "what is inheritance": "Inheritance allows a class to inherit properties and methods from another class. Example: 'Student' class inherits from 'Person' class. Types: Single, Multiple, Multilevel, Hierarchical, Hybrid inheritance.",
    "what is polymorphism": "Polymorphism means 'many forms'. It allows objects of different types to be treated as objects of a common base type. Types: Compile-time (Method Overloading) and Runtime (Method Overriding).",
    
    # Data Structures
    "what is data structure": "A data structure is a way to store and organize data for efficient access and modification. Types: Arrays, Linked Lists, Stacks, Queues, Trees, Graphs, Hash Tables.",
    "explain array": "An array is a collection of elements stored at contiguous memory locations. Access time: O(1), Search time: O(n). Types: 1D, 2D, Dynamic arrays.",
    "what is linked list": "A linked list is a linear data structure where elements are stored in nodes, and each node points to the next node. Types: Singly, Doubly, Circular linked lists. Insertion/Deletion: O(1) at known position.",
    "explain stack": "A stack follows LIFO (Last In, First Out) principle. Operations: Push, Pop, Peek. Applications: Function calls, Expression evaluation, Undo operations.",
    "what is queue": "A queue follows FIFO (First In, First Out) principle. Operations: Enqueue, Dequeue, Front. Types: Simple, Circular, Priority queues.",
    "explain tree": "A tree is a hierarchical data structure with a root node and child nodes. Types: Binary Tree, BST, AVL Tree, B-Tree. Operations: Insert, Delete, Search (O(log n) for balanced trees).",
    
    # Algorithms
    "define algorithm": "An algorithm is a step-by-step procedure to solve a problem or perform a task. Characteristics: Input, Output, Definiteness, Finiteness, Effectiveness.",
    "explain recursion": "Recursion is a process where a function calls itself directly or indirectly to solve a problem. Components: Base case (stopping condition) and Recursive case (function calling itself). Example: Factorial, Fibonacci series.",
    "what is sorting": "Sorting arranges data in a particular order (ascending/descending). Popular algorithms: Bubble Sort O(n²), Quick Sort O(n log n), Merge Sort O(n log n), Heap Sort O(n log n).",
    "explain searching": "Searching finds a specific element in a data structure. Linear Search: O(n), Binary Search: O(log n) for sorted arrays. Binary search is more efficient but requires sorted data.",
    
    # Database Management
    "what is database": "A database is an organized collection of data stored electronically. Types: Relational (SQL), NoSQL (MongoDB), Graph, Document databases.",
    "explain sql": "SQL (Structured Query Language) is used to manage relational databases. Operations: SELECT, INSERT, UPDATE, DELETE. Features: Joins, Indexes, Views, Stored Procedures.",
    "what is normalization": "Database normalization reduces redundancy and improves data integrity. Forms: 1NF, 2NF, 3NF, BCNF. Eliminates duplicate data and ensures data consistency.",
    "explain dbms": "DBMS (Database Management System) is software that manages databases. Features: Data storage, Retrieval, Security, Backup, Concurrency control, ACID properties.",
    
    # Computer Networks
    "what is computer network": "A computer network connects multiple devices to share resources and communicate. Types: LAN, WAN, MAN, PAN. Topologies: Bus, Star, Ring, Mesh.",
    "explain osi model": "OSI (Open Systems Interconnection) model has 7 layers:\n7. Application\n6. Presentation\n5. Session\n4. Transport\n3. Network\n2. Data Link\n1. Physical",
    "what is tcp ip": "TCP/IP is the protocol suite used on the Internet. TCP provides reliable connection-oriented communication, while IP handles addressing and routing of packets.",
    "explain http": "HTTP (HyperText Transfer Protocol) is used for web communication. Methods: GET, POST, PUT, DELETE. Status codes: 200 (OK), 404 (Not Found), 500 (Server Error).",
    
    # Operating Systems
    "what is operating system": "An OS manages computer hardware and software resources. Functions: Process management, Memory management, File system, Device management, Security.",
    "explain process": "A process is a program in execution. Components: Program code, Data, Stack, Heap. States: New, Ready, Running, Waiting, Terminated.",
    "what is memory management": "Memory management handles allocation and deallocation of memory. Techniques: Paging, Segmentation, Virtual memory. Algorithms: First Fit, Best Fit, Worst Fit.",
    "explain scheduling": "CPU scheduling determines which process runs next. Algorithms: FCFS, SJF, Priority, Round Robin. Goals: CPU utilization, Throughput, Response time, Fairness.",
    
    # Software Engineering
    "what is software engineering": "Software Engineering applies engineering principles to software development. Phases: Requirements, Design, Implementation, Testing, Maintenance.",
    "explain sdlc": "SDLC (Software Development Life Cycle) stages:\n1. Planning\n2. Analysis\n3. Design\n4. Implementation\n5. Testing\n6. Deployment\n7. Maintenance",
    "what is testing": "Software testing ensures software quality and correctness. Types: Unit, Integration, System, Acceptance testing. Techniques: Black box, White box, Gray box.",
    
    # Study Tips and Resources
    "study tips": "Effective study tips for CS:\n1. Practice coding daily\n2. Understand concepts, don't memorize\n3. Work on projects\n4. Join coding communities\n5. Read documentation\n6. Teach others what you learn",
    "coding practice": "Best platforms for coding practice:\n1. LeetCode - Algorithm problems\n2. HackerRank - Multiple domains\n3. CodeChef - Competitive programming\n4. GeeksforGeeks - CS concepts\n5. CodeSignal - Technical interviews",
    "resources": "Recommended CS resources:\n1. GeeksforGeeks - Comprehensive tutorials\n2. Coursera/edX - Online courses\n3. YouTube - Visual learning\n4. Stack Overflow - Problem solving\n5. GitHub - Open source projects",
    "interview preparation": "CS interview preparation:\n1. Master data structures and algorithms\n2. Practice system design\n3. Review CS fundamentals\n4. Mock interviews\n5. Build projects portfolio\n6. Study company-specific questions"
}
