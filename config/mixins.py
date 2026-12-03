from django import forms


class BulmaFormMixin:

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            widget = field.widget
            existing_classes = widget.attrs.get("class", "")

            # 1. HTML5 Date, Time, and DateTime inputs
            if isinstance(widget, forms.DateTimeInput):
                widget.input_type = "datetime-local"
                widget.format = "%Y-%m-%dT%H:%M"
                field.input_formats = ["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"]
                self._add_class(widget, existing_classes, "input")

            elif isinstance(widget, forms.DateInput):
                widget.input_type = "date"
                widget.format = "%Y-%m-%d"
                self._add_class(widget, existing_classes, "input")

            elif isinstance(widget, forms.TimeInput):
                widget.input_type = "time"
                widget.format = "%H:%M"
                self._add_class(widget, existing_classes, "input")

            # 2. Textarea
            elif isinstance(widget, forms.Textarea):
                self._add_class(widget, existing_classes, "textarea")

            # 3. Standard single-line text/number/email/url/password inputs
            elif isinstance(
                widget,
                (
                    forms.TextInput,
                    forms.NumberInput,
                    forms.EmailInput,
                    forms.URLInput,
                    forms.PasswordInput,
                ),
            ):
                self._add_class(widget, existing_classes, "input")

            # 4. File inputs (styled via <div class="file"> in template, needs "file-input")
            elif isinstance(widget, forms.FileInput):
                self._add_class(widget, existing_classes, "file-input")

            # Add Bulma's red border state if the bound field has validation errors
            if self.is_bound and field_name in self.errors:
                current = widget.attrs.get("class", "")
                if "input" in current or "textarea" in current:
                    self._add_class(widget, current, "is-danger")

    @staticmethod
    def _add_class(widget, existing_classes, new_class):
        classes = existing_classes.split()
        if new_class not in classes:
            classes.append(new_class)
        widget.attrs["class"] = " ".join(classes)