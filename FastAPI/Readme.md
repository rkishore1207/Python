# Python Fast API

#### Installation
> uv init first-project --bare </br>
> cd first-project </br>
> uv add "fastapi[standard]"</br>
> uvx library-skills</br>
> uv run fastapi dev</br>

* --bare avoids the extra files to be included in the project.
* fastapi[standard] includes the cloud cli also.

* Need to specify the Entry point </br>
``` python
[tool.fastapi]
entrypoint = "main:app"
```

* In OpenAPI, HTTP methods are called as `Operations`
* `@` is called the **Decorator**.

#### Parameters in the Path (Path Parameters)
* If we specify the datatype of the parameter, then Python Fast API itself validates the data and throws the error accordingly.
* Data Validation is Done by **Pydantic**.
* "/items/{item_id}"
* Endpoints(Paths) **order matters**.
* Use `enums` to implement the Predefined values in the path operations.
* Regular path will not be supported in the Route. So, need to specify explicitly. **{file_path:path}**.
* You might need the parameter to contain /home/johndoe/myfile.txt, with a leading slash (/).

#### Query Parameters
* We can pass some of the values through the path using **? and &**.
* We can update new property in dict using update keyword.
* Truthy values are True, 1, On, Yes
* Falsy values are False, 0, Off, No
* If we remove the default assignment from the Query parameters, then those query parameters will be treated as **Required**.

#### Request Parameters
* We have always use `Pydantic model` for Data validation.
* It will automatically verifies the data types, optional, etc.. if not matching, then returns with **422(UnProcessable Entity)**.
* We have to convert the **Pydantic model into Python Dict** for internal python world use. Using `model_dump()`.
* double astreik (**) is used to spread the properties into single dict like Spread operator in Javascript.