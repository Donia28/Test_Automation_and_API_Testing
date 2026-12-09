from count_function import count_word_matches
import pytest

##################### Exercise 1: Basic Parameterized Tests #########################

def test_basic_parameterized_tests_1():
     text = "The cat sat on the mat"
     target = "cat"
     assert count_word_matches(text, target) == 1

def test_basic_parameterized_tests_2():
    text = "Dog dog DOG dOg"
    target = "dog"
    assert count_word_matches(text, target) == 4

def test_basic_parameterized_tests_3():
    text = "Hello world"
    target = "world"
    assert count_word_matches(text, target) == 1

def test_basic_parameterized_tests_4():
    text = "hello hello HELLO"
    target = "hello"
    assert count_word_matches(text, target) == 3

def test_basic_parameterized_tests_5():
    text = "No matches here"
    target = "yes"
    assert count_word_matches(text, target) == 0

def test_basic_parameterized_tests_6():
    text = "catcat cat catdog"
    target = "cat"
    assert count_word_matches(text, target) == 1

def test_basic_parameterized_tests_7():
    text = "a a a"
    target = "a"
    assert count_word_matches(text, target) == 3

##################### Exercise 2: Edge Case Testing ###############################

def test_edge_case_empty_text():
    text = ""
    target = "word"
    assert count_word_matches(text, target) == 0

def test_edge_case_empty_target():
    text = "hello world"
    target = ""
    assert count_word_matches(text, target) == 0

def test_edge_case_both_empty():
    text = ""
    target = ""
    assert count_word_matches(text, target) == 0

def test_edge_case_multiple_spaces():
    text = "hello  world"
    target = "world"
    assert count_word_matches(text, target) == 1

def test_edge_case_leading_spaces():
    text = " cat "
    target = "cat"
    assert count_word_matches(text, target) == 1

def test_edge_case_punctuation_not_handled():
    text = "cat,dog cat"
    target = "cat"
    assert count_word_matches(text, target) == 1

def test_edge_case_single_character():
    text = "x y z"
    target = "x"
    assert count_word_matches(text, target) == 1

##################### Exercise 3: Negative Testing ###############################

def test_neg_test_none_text():
    text = None
    target = "world"
    with pytest.raises(TypeError):
        count_word_matches(text, target)

def test_neg_test_none_target():
    text = "hello world"
    target = None
    with pytest.raises(TypeError):
        count_word_matches(text, target)

def test_neg_test_int_text():
    text = 123
    target = "world"
    with pytest.raises(TypeError):
        count_word_matches(text, target)

def test_neg_test_int_target():
    text = "hello world"
    target = 456
    with pytest.raises(TypeError):
        count_word_matches(text, target)

def test_neg_test_list_text():
    text = ["hello", "world"]
    target = "world"
    with pytest.raises(TypeError):
        count_word_matches(text, target)

def test_neg_test_list_target():
    text = "hello world"
    target =["world"]
    with pytest.raises(TypeError):
        count_word_matches(text, target)
