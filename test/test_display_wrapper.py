from dvader.display_wrapper import DisplayWrapper, create_display_wrapper
from PIL.Image import Image
import unittest


class TestDisplayWrapper(unittest.TestCase):
    def setUp(self):
        self.mock = DisplayMock()
        self.wrapper = DisplayWrapper(self.mock)

    def test_init(self):
        self.assertEqual(self.mock.init_count, 0)
        self.wrapper.init()
        self.assertEqual(self.mock.init_count, 1)

    def test_shutdown(self):
        self.assertEqual(self.mock.init_count, 0)
        self.wrapper.init()
        self.assertEqual(self.mock.init_count, 1)
        self.assertEqual(self.mock.sleep_count, 0)
        self.assertEqual(self.mock.clear_count, 1)

        self.wrapper.shutdown()
        self.assertEqual(self.mock.init_count, 1)
        self.assertEqual(self.mock.sleep_count, 1)
        self.assertEqual(self.mock.clear_count, 2)

    def test_show(self):
        self.assertEqual(self.mock.display_count, 0)
        self.assertEqual(self.mock.getbuffer_count, 0)
        self.wrapper.show(Image())
        self.assertEqual(self.mock.display_count, 1)
        self.assertEqual(self.mock.getbuffer_count, 1)

    def test_sleep(self):
        self.assertEqual(self.mock.sleep_count, 0)
        self.wrapper.sleep()
        self.assertEqual(self.mock.sleep_count, 1)

    def test_wait_until_counter(self):
        counter = 0

        def counter_is_five():
            nonlocal counter
            counter += 1
            return counter == 5

        result = self.wrapper.wait_until(counter_is_five)
        self.assertTrue(result)
        self.assertEqual(counter, 5)

    def test_wait_until_no_render(self):
        self.mock = DisplayMockNoRender()
        self.wrapper = DisplayWrapper(self.mock)

        self.assertEqual(self.mock.render_count, 0)
        result = self.wrapper.wait_until(create_flipping_predicate())
        self.assertTrue(result)
        self.assertEqual(self.mock.render_count, 0)

    def test_wait_until_render(self):
        self.assertEqual(self.mock.render_count, 0)
        result = self.wrapper.wait_until(create_flipping_predicate())
        self.assertTrue(result)
        self.assertEqual(self.mock.render_count, 1)

    def test_wait_until_render_counted(self):
        self.assertEqual(self.mock.render_count, 0)
        result = self.wrapper.wait_until(lambda: self.mock.render_count == 4)
        self.assertTrue(result)
        self.assertEqual(self.mock.render_count, 4)

    def test_wait_until_render_exits(self):
        self.assertEqual(self.mock.render_count, 0)
        self.mock.render_should_succeed = False
        result = self.wrapper.wait_until(lambda: False)
        self.assertFalse(result)
        self.assertEqual(self.mock.render_count, 1)


class TestDisplayWrapperContextManager(unittest.TestCase):
    def test_shutdown_after_noop(self):
        mock = DisplayMock()
        self.assertEqual(mock.init_count, 0)
        with create_display_wrapper(mock):
            pass
        self.assertEqual(mock.init_count, 0)
        self.assertEqual(mock.clear_count, 1)
        self.assertEqual(mock.sleep_count, 1)

    def test_always_shutdown_after_init(self):
        mock = DisplayMock()
        self.assertEqual(mock.init_count, 0)
        with create_display_wrapper(mock) as wrapper:
            wrapper.init()
        self.assertEqual(mock.init_count, 1)
        self.assertEqual(mock.clear_count, 2)
        self.assertEqual(mock.sleep_count, 1)


class DisplayMockNoRender:
    def __init__(self):
        self.init_count = 0
        self.clear_count = 0
        self.getbuffer_count = 0
        self.display_count = 0
        self.sleep_count = 0
        self.render_count = 0
        self.render_should_succeed = True

    def init(self) -> int:
        self.init_count += 1
        return 0

    def Clear(self):
        self.clear_count += 1

    def getbuffer(self, image: Image):
        self.getbuffer_count += 1

    def display(self, image):
        self.display_count += 1

    def sleep(self):
        self.sleep_count += 1

    @property
    def width(self) -> int:
        return -1

    @property
    def height(self) -> int:
        return -1


class DisplayMock(DisplayMockNoRender):
    def render(self):
        self.render_count += 1
        return self.render_should_succeed


def create_flipping_predicate(initial=True):
    def actual_predicate():
        nonlocal initial
        initial = not initial
        return initial
    return actual_predicate
