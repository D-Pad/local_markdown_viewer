# Module 3
Well done. Good use of Maps. They can save a lot of effort when a collection 
has a known key.  You have a good method of performing the validation in the 
Contact class to avoid duplicating code.

Here are some things you could do to improve your code but are not required:

Creating a RegEx is considered an expensive operation. If you had a regular 
expression that was going to be used a lot, then compiling it to a constant 
would be a good idea (the Java Pattern is thread safe):

```java
private static final Pattern PHONE_PATTERN = Pattern.compile("^\\d{10}$");

public void setPhone(String phone) {
	if (phone != null && PHONE_PATTERN.matcher(phone).matches()) {
		this.phone = phone;
	} else {
		throw new IllegalArgumentException("Invalid phone number");
	}
}
```

In a real world case where threading were a concern with the potential of 
multiple users interacting with the program at a single time, then a 
ConcurrentHashMap could be used along with methods that both check for the 
existence of a key and add a value at, what is considered for all practical 
purposes, the same time. For example:
```java
private static final Map<String, Contact> contacts = new ConcurrentHashMap<String, Contact>();

public void addContact(Contact contact) {
	if (contacts.putIfAbsent(contact.getContactID(), contact) != null) {
		throw new IllegalArgumentException("Contact ID must be unique");
	}
}
```
Some of your unit tests in the ContactTest class are really multiple tests in 
one. If all validations being tested in a single test were messed up, then 
you would only see a single test failing. It is better to have each test only 
test one thing - the single responsibility principle applies to tests too. 
You can use JUnit parameterized tests to run the same test method multiple 
times with different inputs, and each run shows as a different test.

You could look into parameterized tests. This is where one testing method 
verifies multiple inputs. For example, the below method will be run multiple 
times. Once for each test string in the ValueSource annotation, and once with 
a null value:
```java
@ParameterizedTest
@ValueSource(strings = {"123456789", "12345678901"})
@NullSource
void testInvalidPhoneNumbers(String testValue){
	assertThrows(IllegalArgumentException.class, () -> {
		new Contact("1", "John", "Doe", testValue, "123 Main St");
		});
}
```

# Module 4 
Well done. All requirements in the rubric have been met. Here are a few 
things that could be done to help improve the quality of the program:

You could look into parameterized tests. This is where one testing method 
verifies multiple inputs. For example, the below method will be run multiple 
times. Once for each test string in the ValueSource annotation, and once with 
a null value:
```java
@ParameterizedTest
@ValueSource(strings = {"123456789", "12345678901"})
@NullSource
void testInvalidPhoneNumbers(String testValue){
	assertThrows(IllegalArgumentException.class, () -> {
		new Contact("1", "John", "Doe", testValue, "123 Main St");
		});
}
```

# Module 5 
Well done. Here are some general coding improvement suggestions that are not 
required for this course but are good to know about:

This assignment was written asking for a Date to be used, but that type is a 
bit outdated. You should look into LocalDate. It was introduced in Java 8 and 
is the current standard for dates in Java.

You can use underscores in numeric literals. This enables you to group digits 
to improve the readability of the number. For example, 10000000 is hard to 
read but 10_000_000 is much [easier.](https://docs.oracle.com/javase/8/docs/technotes/guides/language/underscores-literals.html)

A "magic number" is a hard-coded literal value that appears in your code 
without explanation. The problem isn't that the number is wrong - it's that 
anyone reading the code (including future-you) has no idea what it means, why 
that value was chosen, or where else it might need to change.

Why they're a problem:

 - No context - if (elapsed > 86400000) tells you nothing about why that number 
matters. 
 - Duplication risk - if the same value is used in five places and you 
need to change it, you have to hunt down every occurrence.
 - Error-prone - it's easy to mistype 86400000 as 84600000 and never notice.
 - Hard to maintain - a named constant documents intent; a bare literal doesn't.

**The fix:** extract the value into a well-named constant, declared once, and 
reused everywhere.

```java
public static final long MILLISECONDS_PER_DAY = 24 * 60 * 60 * 1000;
```
Instead of seeing a cryptic 86400000 scattered through the code, anyone 
reading MILLISECONDS_PER_DAY immediately understands its purpose. Writing the 
value as 24 * 60 * 60 * 1000 (rather than the pre-computed literal) is also a 
nice touch - it shows the derivation and makes it easy to verify correctness 
at a glance.

A good rule of thumb: if a number could plausibly be asked "why that value?", 
it belongs in a named constant.


