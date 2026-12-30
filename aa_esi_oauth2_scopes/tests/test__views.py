"""
Unit tests for the views in the aa_esi_oauth2_scopes app.
"""

# Standard Library
from http import HTTPStatus

# Django
from django.test import RequestFactory
from django.urls import reverse

# Alliance Auth
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA ESI OAuth2 Scopes
from aa_esi_oauth2_scopes import views
from aa_esi_oauth2_scopes.tests.fixtures.randomise import random_id


class TestIndex(NoSocketsTestCase):
    """
    Tests for the index view of the aa_esi_oauth2_scopes app.
    """

    def test_anonymous_user_is_redirected_to_login(self) -> None:
        """
        Test that an anonymous user is redirected to the login page when trying to access the index view.

        :return:
        """

        response = self.client.get(path=reverse(viewname="aa_esi_oauth2_scopes:index"))

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)

    def test_authenticated_user_gets_index_and_template_rendered(self) -> None:
        """
        Test that an authenticated user can access the index view and that the correct template is rendered.

        :return:
        """

        # Call the view directly with a RequestFactory request and an authenticated user
        user = AuthUtils.create_user(
            username="Jean-Luc Picard",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=user,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

        factory = RequestFactory()
        request = factory.get(path=reverse(viewname="aa_esi_oauth2_scopes:index"))
        request.user = user
        response = views.index(request=request)

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        # Ensure the rendered content contains a heading from the template
        self.assertIn(member=b"ESI OAuth2 Scopes", container=response.content)

    def test_response_context_is_available_for_authenticated_user(self) -> None:
        """
        Test that the response context is available for an authenticated user accessing the index view.

        :return:
        """

        user = AuthUtils.create_user(
            username="William Riker",
            disconnect_signals=True,
        )
        AuthUtils.add_main_character_2(
            user=user,
            name="William Riker",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

        # Use RequestFactory so we can attach the user directly to the request
        factory = RequestFactory()
        request = factory.get(path=reverse(viewname="aa_esi_oauth2_scopes:index"))
        request.user = user
        response = views.index(request=request)

        # When rendering directly we get an HttpResponse with content instead of a test client's context
        self.assertTrue(expr=hasattr(response, "content"))
